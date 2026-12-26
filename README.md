# RFeX GIS Community Edition (`rfex-gis-ce`) — Freeware + Open Community Add-On SDK

**Live Browser App (Free Forever):** https://gis.rfex.app/ · **Desktop Releases:** [GitHub Releases (`v1.0.0`)](https://github.com/rfex-one/rfex-gis-ce/releases) · **Platform Home:** https://rfex.one/

**RFeX GIS Community Edition** is a freeware 2D/3D telecom and geospatial GIS workstation for Windows desktop and modern browsers, paired with an **MIT-licensed Open Community Add-On SDK** (Python, Spatial SQL, C#/.NET examples, and 16 community language packs).

![RFeX GIS Community Edition Workspace](./assets/rfex_gis_ce_preview.png)

---

## Key Capabilities (Freeware)
- **Zero-Upload Local Workspace:** Open local GeoTIFF / COG, GeoPackage (`.gpkg`), GeoJSON, Shapefile, KML/KMZ, MapInfo TAB, and telecom cell-file tables directly from your workstation.
- **2D & 3D Telecom GIS Tools:** 360° bearing protractor, DEM & Microwave Fresnel $F_1$ terrain profiles, KPI Color Legends, Drawing Layers, and Spatial SQL queries.
- **Built-In RF Engineer Workflows:** Cell/sector overlays, TA overshoot inspection, PCI/PSC collision checks, and direct open-format exchange with QGIS, Google Earth, and RFeX Planning / Analyze suites.
- **Open Community Extensibility (`MIT`):** Write and share your own RF or GIS add-ins in Python (`sdk/python/rfex_sdk.py`), Spatial SQL, or C#/.NET, or contribute translations under `locales/`.

---

## Pair With Free Open Community Geodata (`CC BY 4.0`)
Open ready-to-use Myanmar & global datasets directly inside RFeX GIS Community Edition:
- **15 States & Regions `20 m` 14-Class Open LULC + `20 m` Bare-Earth DTM COGs:** [`rfex-one/rfgeomaps-community-maps` (`v1.0.0`)](https://github.com/rfex-one/rfgeomaps-community-maps/releases/tag/v1.0.0)
- **Nationwide + 15 Separate State/Region Bilingual Myanmar/English 2026 Vectors & Overture 2026 Layers:** [`rfex-one/rfgeomaps-community-maps` (`v1.0.0-vectors-2026`)](https://github.com/rfex-one/rfgeomaps-community-maps/releases/tag/v1.0.0-vectors-2026)
- **Myanmar 2024 Interactive Population Atlas (`CC BY-NC 4.0`, Online Browse):** https://pop.rfex.app/

---

## Repository Layout (Zero Core Engine Source)
| Path | Contents | License |
|---|---|---|
| [GitHub Releases](https://github.com/rfex-one/rfex-gis-ce/releases) | Compiled Windows 64-bit Portable Freeware binary (`RFeX-GIS-CE-v1.0.0-win64-Portable.zip`) + `SHA256SUMS.txt` | **Freeware EULA** (`LICENSE_FREEWARE.txt`) |
| `sdk/python/rfex_sdk.py` | Zero-dependency Python Add-In SDK (`rfex-addin/1.1`) | **MIT** (`sdk/LICENSE-MIT.txt`) |
| `plugins/` | Working sample Add-Ins (Timing Advance Analyzer, KPI Color Legend, Spatial SQL Audit) | **MIT** |
| `sdk/examples/` | Additional Python, C#/.NET, and SQL plugin examples | **MIT** |
| `locales/` | 16 community UI language packs (`en`, `my`, `vi`, `th`, `id`, `ja`, `ko`, `zh`, `ar`, `hi`, etc.) | **MIT** |
| `scripts/` | Automated community PR & safety validators (`validate_community_pr.py`, `verify_zero_core_source.py`) | **MIT** |

---

## Licensing Boundary
- **Compiled Application (`gis.rfex.app` & desktop binaries):** Distributed under [`LICENSE_FREEWARE.txt`](./LICENSE_FREEWARE.txt) — free forever for personal, academic, NGO, and internal commercial workflows. Core application source code remains proprietary to RFeX.
- **Add-On SDK, Sample Plugins & Language Packs (`sdk/`, `plugins/`, `locales/`):** Open-source under the **MIT License** ([`sdk/LICENSE-MIT.txt`](./sdk/LICENSE-MIT.txt)).
- **Third-Party Open-Source Components:** All bundled third-party components use permissive licenses (`MIT`, `Apache-2.0`, `BSD`, `ISC`) — zero `GPL`/`LGPL`/`AGPL`. See [`THIRD_PARTY_NOTICES.md`](./THIRD_PARTY_NOTICES.md).

## Validation
```bash
python scripts/validate_community_pr.py --locales locales --plugins plugins
python scripts/verify_zero_core_source.py
```

Support & follow: https://rfex.one/ · https://rfex.app/ · https://github.com/rfex-one
