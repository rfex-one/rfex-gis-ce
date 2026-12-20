"""Example RFeX GIS Community Edition Python Plugin — Sector Footprint Buffer."""
import json
from pathlib import Path

def run_plugin(input_geojson: str, output_geojson: str, radius_m: float = 500.0) -> dict:
    data = json.loads(Path(input_geojson).read_text(encoding="utf-8"))
    for feat in data.get("features", []):
        feat.setdefault("properties", {})["rfex_plugin_radius_m"] = radius_m
    Path(output_geojson).write_text(json.dumps(data, indent=2), encoding="utf-8")
    return {"ok": True, "features": len(data.get("features", [])), "radius_m": radius_m}
