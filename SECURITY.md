# Security Policy

## Reporting a Vulnerability
To report a security issue in **RFeX GIS Community Edition** or any community add-in in this repository, please email **support@rfex.app** or **info@rfex.one** with reproduction details. Do not open public issues for unpatched vulnerabilities.

## Community Add-In Safety Policy
All community pull requests are automatically scanned by `scripts/validate_community_pr.py`:
- Permissive open-source licenses only (`MIT`, `Apache-2.0`, `BSD-2-Clause`, `BSD-3-Clause`, `ISC`, `CC0-1.0`).
- No dynamic code execution (`eval`, `exec`, `__import__`) and no copyleft (`GPL`/`LGPL`/`AGPL`) imports.
- All local project folders operate zero-upload on your workstation by default.
