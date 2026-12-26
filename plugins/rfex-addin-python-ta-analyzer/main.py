"""RFeX Community Python RF Plugin — Timing Advance (TA) & Overshooter Footprint Analyzer.

Demonstrates the MIT `rfex_sdk.py` plugin contract:
  1. Zero PyQt / Zero GPL boilerplate (runs in RFeX GIS, Jupyter, CLI, or QGIS/ArcGIS wrappers)
  2. Zero-copy Apache Parquet cell ingestion (`rfex_sdk.load_cells()`)
  3. Direct colored GeoJSON TA wedge output onto the RFeX 60 FPS MapCanvas
  4. Summary table (`output_table.json`) + Matplotlib TA histogram (`ta_distribution.png`)

SPDX-License-Identifier: MIT
"""

import math
import rfex_sdk

hw = rfex_sdk.hardware()
p = rfex_sdk.params()
max_ta_km = float(p.get("max_ta_km", 2.5))
beam_deg = float(p.get("beamwidth_deg", 65.0))
target_band = str(p.get("target_band", "ALL")).strip().upper()
max_sectors = int(p.get("max_sectors", 120))

df = rfex_sdk.load_cells("pandas")
if len(df) == 0:
    print("No active cells found on MapCanvas. Load a Cell Database first.")
    rfex_sdk.emit_layer([], name="TA Overshooter Footprint (Empty)")
    raise SystemExit(0)

if target_band and target_band != "ALL" and "band" in df.columns:
    df = df[df["band"].astype(str).str.upper().str.contains(target_band, na=False)].copy()

df = df.head(max_sectors).copy()


def sector_wedge(lon: float, lat: float, az_deg: float, bw_deg: float, radius_km: float) -> list:
    """Build a directional WGS84 sector arc polygon."""
    pts = [[lon, lat]]
    half = bw_deg / 2.0
    steps = 12
    lat_rad = math.radians(lat)
    km_per_deg_lat = 111.32
    km_per_deg_lon = max(1e-6, 111.32 * math.cos(lat_rad))
    for i in range(steps + 1):
        ang = math.radians(az_deg - half + (bw_deg * i / steps))
        dx_km = radius_km * math.sin(ang)
        dy_km = radius_km * math.cos(ang)
        pts.append([round(lon + dx_km / km_per_deg_lon, 6), round(lat + dy_km / km_per_deg_lat, 6)])
    pts.append([lon, lat])
    return [pts]


features = []
table_rows = []
ta_values_km = []

for row in df.itertuples(index=False):
    lat = float(getattr(row, "lat", 0.0) or 0.0)
    lon = float(getattr(row, "lon", 0.0) or 0.0)
    if lat == 0.0 and lon == 0.0:
        continue
    az = float(getattr(row, "azimuth", 0.0) or 0.0)
    h_m = max(8.0, float(getattr(row, "height", 28.0) or 28.0))
    tot_tilt = max(0.8, float(getattr(row, "total_tilt", 4.0) or 4.0))

    # Physics-anchored P90 TA serving distance (upper -3 dB beam projection capped to macro range)
    upper_deg = max(0.45, tot_tilt - 2.5)
    est_ta_km = round(min(18.0, (h_m / math.tan(math.radians(upper_deg))) / 1000.0), 2)
    lte_ta_index = int(round((est_ta_km * 1000.0) / 78.12))  # 3GPP TS 36.213 1 TA = 78.12 m
    overshoot = est_ta_km > max_ta_km
    status = "OVERSHOOT" if overshoot else ("WATCH" if est_ta_km > max_ta_km * 0.8 else "OPTIMAL")
    color = "#ef4444" if overshoot else ("#f59e0b" if status == "WATCH" else "#22c55e")

    ta_values_km.append(est_ta_km)
    cid = str(getattr(row, "cell_id", getattr(row, "id", "CELL")))
    sid = str(getattr(row, "site_id", "SITE"))
    band = str(getattr(row, "band", "LTE"))

    features.append({
        "type": "Feature",
        "geometry": {
            "type": "Polygon",
            "coordinates": sector_wedge(lon, lat, az, beam_deg, min(est_ta_km, 8.0)),
        },
        "properties": {
            "name": f"{cid} (TA P90={est_ta_km} km)",
            "site_id": sid,
            "cell_id": cid,
            "band": band,
            "azimuth": az,
            "total_tilt": tot_tilt,
            "est_ta_p90_km": est_ta_km,
            "lte_ta_index": lte_ta_index,
            "ta_status": status,
            "fill": color,
            "stroke": color,
        },
    })
    table_rows.append({
        "site_id": sid,
        "cell_id": cid,
        "band": band,
        "height_m": round(h_m, 1),
        "total_tilt_deg": round(tot_tilt, 1),
        "est_ta_p90_km": est_ta_km,
        "lte_ta_index": lte_ta_index,
        "status": status,
        "recommended_ret_delta_deg": round(min(4.0, (est_ta_km - max_ta_km) * 0.8), 1) if overshoot else 0.0,
    })

table_rows.sort(key=lambda r: r["est_ta_p90_km"], reverse=True)
overshoot_cnt = sum(1 for r in table_rows if r["status"] == "OVERSHOOT")

rfex_sdk.emit_layer(
    features,
    name=f"TA Footprint ({target_band} · >{max_ta_km} km)",
    style={"color_field": "fill", "opacity": 0.38, "stroke_width": 1.6},
)
rfex_sdk.emit_table(table_rows[:200])

try:
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(7.6, 4.2))
    ax.hist(ta_values_km, bins=18, color="#0F4CD6", alpha=0.82, edgecolor="#0B1A33")
    ax.axvline(max_ta_km, color="#ef4444", linestyle="--", linewidth=2, label=f"Target Max TA ({max_ta_km} km)")
    ax.set_title(f"Estimated Timing Advance (TA P90) Distribution — {len(table_rows)} Sectors ({overshoot_cnt} Overshooters)")
    ax.set_xlabel("Serving TA Distance (km)")
    ax.set_ylabel("Sector Count")
    ax.grid(True, alpha=0.25)
    ax.legend()
    plt.tight_layout()
    rfex_sdk.emit_chart(fig, "ta_distribution.png")
except Exception as exc:
    print(f"Chart skipped: {exc}")

print(
    f"[RFeX Python TA Plugin] Mode={hw['mode']} | Threads={hw['threads']} | NPU={hw['npu_device']}\n"
    f"Analyzed {len(table_rows)} sectors (band={target_band}) -> {overshoot_cnt} Overshooters (> {max_ta_km} km) flagged.\n"
    f"Emitted {len(features)} colored TA polygons directly to RFeX MapCanvas!"
)
