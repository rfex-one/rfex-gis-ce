# Regression QA & Live/Simulated Capability Evidence — `rfex-gis-suite`

> **Last Verified Run (UTC):** `2026-12-19T15:41:20Z` · **Maturity:** **`80%`**  
> **Master Cross-Suite QA Ledger:** [`rfex-one-architecture/docs/qa/CAPABILITY_AND_QA_EVIDENCE.md`](https://github.com/rfex-one/rfex-one-architecture/blob/main/docs/qa/CAPABILITY_AND_QA_EVIDENCE.md)

## 1. Current Capability Scorecard (Developer Quick View)
- **Proven Working Right Now:** Zero-GDAL Apache-2.0 Rust GIS (`19` Cargo crates, `cargo deny` green), `egui`/`wgpu` desktop + WASM, GeoParquet/COG/PMTiles/SHP/KML, azimuth protractor, elevation profile & RF sector utilities
- **Beta / Simulated Target:** `modules/rfex-gis-pro` `.rfmap` v1 streaming & `modules/rfex-geolocation` H3 subscriber triangulation
- **Next Sprint Focus:** Sprints 5-6: Automated public `rfex-gis-ce` Snapshot-Trunk release & 3D geolocation overlay
- **3-Minute Verification Command:** `cargo test -p rustgis-geom && cargo deny check licenses bans sources`

---

## 2. Automated Simulated Regression Test Results (Freshly Executed)

| Check ID | Suite | Runner | Commit | Status | Passed / Failed / Skipped | Elapsed |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `sim-gis-rust-core` | Zero-GDAL RustGIS Geometry, Geodesics, UTM/MGRS & Triangulation Tests (rustgis-geom) | `cargo` | `ad4969e` | **PASS** | `60` / `0` / `0` | `1135 ms` |
| `sim-gis-sbom` | RFeX-GIS Apache-2.0 / Zero-GPL SBOM Audit (cargo deny) | `gate` | `ad4969e` | **PASS** | `1` / `0` / `0` | `2449 ms` |

---

## 3. Verified Live-Data & Open-Data Field Evidence
### Zero-GDAL Rust GIS & Geodata Streaming QA (`live-06-gis-zero-gdal`)
- **Dataset & License Track:** COG / GeoParquet 1.1 / PMTiles v3 / Singapore Marina Bay RF Sector Overlay (*Track A (Apache-2.0 / MIT terrio — Zero GPL/GDAL)*)
- **Measured Evidence:** 15 ms live RSRP sector overlay render, interactive azimuth protractor + elevation profile, cargo-deny 100% green across 19 Cargo crates
- **Status:** **`PROVEN_LIVE`**

![Zero-GDAL Rust GIS & Geodata Streaming QA](../../docs/screenshots/09_gis_studio_rf_verdict.png)

