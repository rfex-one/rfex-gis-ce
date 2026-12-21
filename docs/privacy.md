# Privacy Policy — RFeX GIS Community Edition (`rfex-gis-ce`)

RFeX GIS Community Edition (desktop application, command-line tool, and browser web application at `https://gis.rfex.app/`) collects **no third-party analytics, no advertising trackers, and no usage telemetry**.

Local geospatial files, vector layers, rasters, and project workspaces are processed **100% locally on your device** (including zero-upload browser processing when opening local files or folders). Features that contact remote services only do so when you explicitly invoke them, as documented below.

## 1. Zero-Upload Local Processing & Diagnostics

- **Local Files & Projects:** GeoTIFF/COG, GeoPackage, GeoParquet, GeoJSON, Shapefile, KML/KMZ, MIF/MID, GPX, and `.rgis` projects opened from your device stay on your device and are never uploaded to RFeX servers.
- **Session Diagnostics:** The optional Diagnostics pane keeps a bounded, in-memory log of messages and failed tile or network requests for the current session only. It is not telemetry: nothing is uploaded automatically, written to preferences, or saved in a project. Credentials, URL userinfo, query strings, and authorization headers are scrubbed before diagnostic entries are retained. Review copied diagnostics before sharing them, as local file or layer names may appear.

## 2. Optional Online Geospatial Services

Remote requests occur only when you enable or invoke online features:

- **Place Search & Geocoding:** Queries sent via *Locate / Geocode* contact OpenStreetMap Nominatim (or a geocoding endpoint you explicitly configure).
- **Routing / Directions:** Route requests contact FOSSGIS Valhalla (or a routing server you explicitly configure) only after your confirmation.
- **Online Basemaps & Remote Cloud Data:** Loading web map tiles, vector styles, remote Cloud-Optimized GeoTIFFs, STAC catalogs, or database connections sends standard HTTP/connection requests (including your IP address and requested map extent) directly to the server you configured. Their respective privacy policies apply.

## 3. Optional Connected Assistant

When you optionally enable the Connected Assistant, requests are sent exclusively to the model provider or local endpoint you configure (such as a local Ollama / OpenAI-compatible endpoint). Requests include your prompt and the map metadata or tool outputs you authorize. Do not send confidential datasets to external providers unless authorized by your organization's policy.

## 4. Plugins & Release Updates

- **Plugins:** Installing third-party WebAssembly or Python plugins fetches packages only from sources you select. Review plugin permissions and publishers before installing; see [Plugins](plugins.md).
- **Desktop Update Checks:** Checking for updates queries GitHub Releases for `rfex-one/rfex-gis-ce` only when requested and downloads signed installers and `SHA256SUMS` directly from GitHub Releases.
- **Browser Service Worker:** The web app at `https://gis.rfex.app/` uses a standard same-origin service worker strictly for offline app-shell caching and reload prompts.

## 5. No Website Analytics or Tracking Cookies

Neither the desktop app, the CLI, the documentation, nor `https://gis.rfex.app/` loads third-party web analytics platforms, advertising networks, or cross-site tracking cookies. For full legal and privacy terms across RFeX web properties, see [https://rfex.one/legal/privacy](https://rfex.one/legal/privacy).
