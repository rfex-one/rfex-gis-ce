# Contributing to `rfex-gis-ce`

Welcome! This public MIT hub lets telecom engineers worldwide improve translations and share permissive RF plugins for **RFeX GIS Community Edition**.

## 1. Fix a Wrong Translation (2 Minutes — No Coding Needed)
1. Open `locales/<code>.rfexlang.json` (e.g., `th.rfexlang.json`, `id.rfexlang.json`, `ur.rfexlang.json`, `ar.rfexlang.json`).
2. Click **Edit (pencil icon)** on GitHub, fix the string value, keep `{placeholders}` (like `{count}` or `{name}`) intact, and keep standard 3GPP RF acronyms (`RSRP`, `PCI`, `TA`, `Fresnel F1`).
3. Submit a Pull Request — GitHub Actions (`validate_community_pr.py`) will automatically check JSON validity, placeholder parity, and coverage!

## 2. Add a New Language Pack
1. Copy `locales/en.template.rfexlang.json` to `locales/<iso_code>.rfexlang.json`.
2. Fill in `code`, `english_name`, `native_name`, `direction` (`"ltr"` or `"rtl"`), and translate the keys under `"strings"`.
3. Partial translations are welcome (missing keys safely fall back to English in RFeX GIS Community Edition!).
4. Test immediately in your local RFeX app via **Language Picker → Import `.rfexlang.json`**, then open a Pull Request.

## 3. Build & Share a Python RF Plugin (`rfex-addin/1.1`)
Create a folder under `plugins/<your-plugin-id>/` with two files:
1. `plugin.json` (`"schema": "rfex-addin/1.1"`, `"capability": "python-tool"`, `"license": "MIT"`, `"entry": "main.py"`, plus declarative `"inputs": [...]` so RFeX auto-generates your UI form!).
2. `main.py` using our zero-dependency MIT `rfex_sdk.py`:
```python
import rfex_sdk

df = rfex_sdk.load_cells("pandas")
params = rfex_sdk.params()
# ... run your Timing Advance / PCI / KPI / Geolocation logic ...
rfex_sdk.emit_layer(features, name="My RF Audit Layer")
rfex_sdk.emit_table(summary_rows)
```
Because `rfex_sdk.py` uses open Apache Parquet + GeoJSON, your exact same `main.py` also runs standalone from CLI (`python main.py --input cells.parquet --out ./out`) or inside a thin QGIS Processing / ArcGIS `.pyt` wrapper without GPL or PyQt!
