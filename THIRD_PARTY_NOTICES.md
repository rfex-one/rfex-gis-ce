# Third-Party Open-Source Notices (`RFeX GIS & 3D / Web Planning Suite v0.1.0`)

This product includes software and open geospatial data developed by third parties, all licensed strictly under permissive open-source or open-data licenses (`MIT`, `Apache-2.0`, `BSD-2-Clause`, `BSD-3-Clause`, `ISC`, `Public Domain`, `ODbL`, `CC-BY-4.0`, `CC-BY-SA`, `CDLA-Permissive-2.0`). Zero `GPL`, `AGPL`, or `LGPL` runtime libraries are shipped. All RFeX RF & GIS engineering tools are original implementations based on published 3GPP (`TS 36.101`, `TS 36.213`, `TS 38.104`, `TS 38.214`, `TR 38.901`) and ITU-R specifications.

| Component | License | Copyright / Attribution | Purpose |
|---|---|---|---|
| **RFeX Planning Suite** | Apache-2.0 | RFeX Contributors | Outdoor Cellular, Indoor/DAS, Wi-Fi, Microwave/xHaul RF engines & workstation |
| **MapLibre GL JS (`maplibre-gl`)** | BSD-3-Clause | MapLibre Contributors | Native daily 2D / 2.5D / 3D WebGL2 GIS canvas, vector layers & 3D building extrusions |
| **PMTiles (`pmtiles`)** | BSD-3-Clause | Protomaps Contributors | Single-file serverless vector/Overture building tile archive reader |
| **Turf.js (`@turf/area`, `@turf/length`, `@turf/buffer`, `@turf/boolean-point-in-polygon`)** | MIT | TurfJS Contributors | Client-side geodesic area/length/buffer micro-operations |
| **GeoLibre (Embed Build)** | MIT | GeoLibre / OpenGeos Contributors | Optional on-demand Advanced GIS bridge (Cesium 3D globe, DuckDB SQL, Whitebox). Optional copyleft files (`gdal3*`, `postgis.tar*`) stripped via `strip-geolibre-gpl.mjs` and blocked at runtime (`http::license_blocked`). |
| **Three.js** | MIT | Three.js Authors | Indoor 3D building cutaway & 3D antenna lobe mesh rendering |
| **React 19 / React DOM** | MIT | Meta Platforms, Inc. | Frontend UI framework |
| **Zustand** | MIT | Poimandres Contributors | Client state management |
| **Tailwind CSS** | MIT | Tailwind Labs Inc. | Utility styling |
| **Vite** | MIT | Evan You & Vite Contributors | Frontend build tool |
| **Lucide React** | ISC | Lucide Contributors | Vector UI iconography |
| **SQLite / rusqlite** | Public Domain / MIT | SQLite Consortium & rusqlite Contributors | Zero-setup ANSI-SQL local project database |
| **rust-postgres / tokio-postgres-rustls** | MIT / Apache-2.0 | Steven Fackler & Contributors | Native PostgreSQL on-premises client |
| **rust-mysql-simple (`mysql`)** | MIT / Apache-2.0 | Anatoly Ikorsky & Contributors | Native MySQL / MariaDB on-premises client |
| **rayon, serde, serde_json, tiff, png, zip, base64, sysinfo, proj4rs, geo, parquet** | MIT / Apache-2.0 / BSD | Respective Rust Crate Authors | Parallel RF solver, COG/GeoTIFF I/O, OpenXML `.xlsx`/`.docx`/`.pptx` compilation, hardware telemetry, GeoParquet |
| **itm-rs (NTIA ITM)** | MIT | NTIA / itm-rs Contributors | Longley-Rice Irregular Terrain Model propagation |
| **OpenStreetMap / OpenTopoMap / Esri World Imagery / Overture Maps** | ODbL / CC-BY-SA / CDLA-Permissive-2.0 | OSM Contributors, Esri, Overture Maps Foundation | Basemaps & open geospatial elevation/building datasets |
| **AWS Open Data Mapzen Terrarium 30m DEM** | Open Data / Public Domain (SRTM/ASTER/GMTED) | Mapzen / AWS Open Data Contributors | On-demand global 30m elevation tiles for 3D terrain & LoS/Fresnel F1 profiles |
| **ESA WorldCover 2021 (10m LULC) & Esri Sentinel-2 10m Land Cover** | CC-BY-4.0 | ESA WorldCover Consortium / Impact Observatory, Microsoft & Esri | On-demand global 10m land-use/land-cover RF clutter raster overlays |
| **WorldPop Global 100m Population API** | CC-BY-4.0 | WorldPop (University of Southampton) | On-demand zonal population totals & density per km² for RF coverage planning |
| **Worldwide MCC/MNC Operator Table (`mcc-mnc-table`)** | MIT | Copyright (c) 2016 Mustafa Al-Bassam (ITU-T E.212 Open Registry) | On-demand downloadable worldwide PLMN (`MCC-MNC`) operator lookup table shared across RFeX Suite tools |

Full MIT and Apache-2.0 license texts apply to each component listed above and are verified automatically via `cargo deny check licenses`.
