# RFeX GIS Community Edition (`rfex-gis-ce`) — `v1.1.0` Freeware + Open Add-In Registry

**Live Browser App (Free Forever):** https://gis.rfex.app/ · **Desktop Releases:** [GitHub Releases](https://github.com/rfex-one/rfex-gis-ce/releases) · **Platform Home:** https://rfex.one/

**RFeX GIS Community Edition** is a freeware 2D/3D telecom and geospatial GIS workstation for desktop and modern browsers. Release **`v1.1.0`** pairs a **lean base core** with an **Add-In Manager** backed by this repository's public MIT/Apache-2.0 registry (`addons/registry.json`), plus the open Python / Spatial SQL / C# Add-On SDK and 16 community language packs.

![RFeX GIS Community Edition Workspace](./assets/rfex_gis_ce_preview.png)

---

## `v1.1.0` Clean Base Core + GitHub Add-In Manager
- **Zero-Upload Local Workspace:** Open local GeoTIFF / COG, GeoPackage (`.gpkg`), GeoJSON, Shapefile, KML/KMZ, MapInfo TAB, and multi-band telecom site/sector tables directly from your workstation with an automatic local SQLite R-Tree side-cache.
- **Lean Base Core:** Ships the 8-tab context ribbon (`Home`, `Layer`, `Sites & Sectors`, `Draw & Route`, `Spatial & SQL`, `Symbology`, `View & Layout`, `Add-Ins`), 12 vector symbol sprites, **Line-of-Sight Probe** (`LOS Probe`) with Fresnel $F_1$ terrain profile, **Band Overlay Template** editor, and **Symbology Manager** — keeping everyday workflows fast and uncluttered.
- **Optional Installable Add-Ins (`addons/registry.json`):** Enable specialized modules on demand through **Add-In Manager** instead of crowding the core UI:
  - **RF Audit Add-Ins (7):** PCI Collision Audit, Cross-Feeder Detection, Neighbor Spider Lines, TA Distribution, Voronoi & ISD, Static 360° Rings, and OSS KPI Importer & Styler.
  - **Cartography, xHaul & NTN Add-Ins (3):** Cartographic Templates Pack, MW Lite (`MIT`), and NTN Community (`Apache-2.0`).
  - **Processing, SDK & Automation (3):** Heavy Geoprocessing & Classification Tab, Python / Rust / C# Plugin SDK (`.rfexplugin`), and AI MCP Automation Bridge.
- **Open Community Extensibility (`MIT`):** Write and share your own `.rfexplugin` packages using `sdk/python/rfex_sdk.py`, Spatial SQL, or C#/.NET examples, or contribute UI translations under `locales/`.

---

## Open-Access Data Boundary & Commercial Maps
**RFeX GIS Community Edition** includes open-access basemaps, elevation tiles, and synthetic zero-PII demo workspaces only:
- **15 States & Regions `20 m` 14-Class Open LULC + `20 m` Bare-Earth DTM COGs (`CC BY 4.0`):** [`rfex-one/rfgeomaps-community-maps` (`v1.0.0`)](https://github.com/rfex-one/rfgeomaps-community-maps/releases/tag/v1.0.0)
- **Nationwide + 15 Separate State/Region Bilingual Vectors & Overture 2026 Layers (`CC BY 4.0`):** [`rfex-one/rfgeomaps-community-maps` (`v1.0.0-vectors-2026`)](https://github.com/rfex-one/rfgeomaps-community-maps/releases/tag/v1.0.0-vectors-2026)
- **Interactive Population Atlas (`CC BY-NC 4.0`, Online Browse):** https://pop.rfex.app/
- **Commercial High-Resolution Maps (`10 m`–`0.5 m` clutter, DTM/DSM & population grids):** Not bundled in Community Edition; licensed separately through **[rfgeomaps.com](https://rfgeomaps.com/)**.

---

## Repository Layout (Zero Core Engine Source)
| Path | Contents | License |
|---|---|---|
| [GitHub Releases](https://github.com/rfex-one/rfex-gis-ce/releases) | Compiled desktop freeware packages (`Windows`, `macOS`, `Linux`) + `SHA256SUMS.txt` | **Freeware EULA** (`LICENSE_FREEWARE.txt`) |
| `addons/registry.json` | Machine-readable Add-In catalog (`rfex.addin-registry.v1`, 13 entries) for `https://gis.rfex.app/` | **MIT** |
| `addons/blocklist.json` | Security revocation feed (`rfex.addin-blocklist.v1`) | **MIT** |
| `sdk/python/rfex_sdk.py` | Zero-dependency Python Add-In SDK (`rfex-addin/1.1`) | **MIT** (`sdk/LICENSE-MIT.txt`) |
| `plugins/` | Working sample Add-Ins (Timing Advance Analyzer, KPI Color Legend, Spatial SQL Audit) | **MIT** |
| `sdk/examples/` | Additional Python, C#/.NET, and SQL plugin examples | **MIT** |
| `locales/` | 16 community UI language packs (`en`, `my`, `vi`, `th`, `id`, `ja`, `ko`, `zh`, `ar`, `hi`, etc.) | **MIT** |
| `scripts/` | Automated community PR & safety validators (`validate_community_pr.py`, `verify_zero_core_source.py`) | **MIT** |

---

## Licensing Boundary
- **Compiled Application (`https://gis.rfex.app/` & desktop binaries):** Distributed under [`LICENSE_FREEWARE.txt`](./LICENSE_FREEWARE.txt) — free forever for personal, academic, NGO, and internal commercial workflows. Core application source code remains proprietary to RFeX.
- **Add-In Registry, SDK, Sample Plugins & Language Packs (`addons/`, `sdk/`, `plugins/`, `locales/`):** Open-source under the **MIT License** ([`sdk/LICENSE-MIT.txt`](./sdk/LICENSE-MIT.txt)), except external Apache-2.0 community repositories noted in `addons/registry.json`.
- **Third-Party Open-Source Components:** All bundled third-party components use permissive licenses (`MIT`, `Apache-2.0`, `BSD`, `ISC`) — zero `GPL`/`LGPL`/`AGPL`. See [`THIRD_PARTY_NOTICES.md`](./THIRD_PARTY_NOTICES.md).

## Validation
```bash
python scripts/validate_community_pr.py --locales locales --plugins plugins
python scripts/verify_zero_core_source.py
```

Support & follow: https://rfex.one/ · https://rfex.app/ · https://rfgeomaps.com/ · https://github.com/rfex-one
