# RFeX GIS Community Edition (`rfex-gis-ce`)

> **100% Standalone 2D / 3D Telecom & Geospatial GIS — Open Community Edition (Browser + Native Windows / macOS / Linux)**  
> Decoupled completely from commercial RF Planning tools · Apache-2.0 & MIT Open Attribution · Voluntary Support via [Buy Me a Coffee (`@sithuhein_rfex`)](https://buymeacoffee.com/sithuhein_rfex)

[![Live Standalone Web App](https://img.shields.io/badge/Live_Web_App-gis.rfex.app-0F766E)](https://gis.rfex.app/)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](./LICENSE)
[![Security: Signed Releases](https://img.shields.io/badge/Releases-Signed_%2B_SLSA_L3-0F4CD6)](./SECURITY.md)

## Key Capabilities
- **Standalone Architecture:** Runs independently in browser (`https://gis.rfex.app/`) or natively on **Windows, macOS, and Linux** with zero Planning Suite dependencies and zero external map-embed drop-ins.
- **Zero-Upload Privacy:** Local files and folders are processed directly on your device with zero third-party analytics or telemetry. See [docs/privacy.md](./docs/privacy.md).
- **Multi-Format Geospatial Engine:** Native GeoTIFF/COG, GeoPackage, GeoParquet, GeoJSON, Shapefile, KML/KMZ, MIF/MID, GPX, and PMTiles.
- **Built-In Native 3D WebGL Terrain & Telecom Utilities:** 360° bearing protractor, azimuth/tilt inspection, multi-vertex Fresnel F1 terrain profiles, and site sector styling.
- **Extensible Plugin & SQL Ecosystem:** Write and bind custom tools in **Python** (`apps/rustgis-python`, `examples/plugins/python/`), **Rust** (`crates/plugins`), **C# / .NET** (`examples/plugins/csharp/`), or **Static SQL Queries** (`examples/plugins/sql/`).

## Verified Live Screenshots
| Standalone Telecom GIS & RF Layer Inspection | Protractor, Elevation & Bearing Utilities |
| :---: | :---: |
| ![RFeX GIS Daylight View](docs/screenshots/27_gis_rfex_daylight_blue_red.png) | ![RFeX GIS Protractor & Elevation](docs/screenshots/11_gis_protractor_elev.png) |

## Install & Build From Source
- **Web App (Instant, Zero Install):** Open [https://gis.rfex.app/](https://gis.rfex.app/)
- **Prebuilt Releases (Windows / macOS / Linux):** Download signed archives and `SHA256SUMS` from [GitHub Releases](https://github.com/rfex-one/rfex-gis-ce/releases) and verify signatures against `security/rfex-release-public.asc`.
- **Build From Source:**
  ```bash
  cargo build --release --locked -p rustgis -p rustgis-cli
  cargo test -p rustgis-geom
  ```

## Attribution & Open-Source Licensing
Built with full respect for permissive open-source foundations (RustGIS, GeoLibre, MapLibre, Apache-2.0 / MIT crates). Licensed under **Apache-2.0** (see [LICENSE](./LICENSE), [ATTRIBUTION.md](./ATTRIBUTION.md), and [THIRD-PARTY-LICENSES.txt](./THIRD-PARTY-LICENSES.txt)).
