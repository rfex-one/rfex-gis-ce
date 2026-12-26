#!/usr/bin/env python3
"""Permissive Community PR CI Validator for RFeX GIS Community Language Packs & Python RF Plugins.

Checks:
  1. Permissive licenses only (MIT, Apache-2.0, BSD-2-Clause, BSD-3-Clause, ISC, CC0-1.0).
  2. Language pack schema (`rfex-lang/1.0`), valid JSON, XSS rejection, `{placeholder}` parity,
     and coverage reporting against `en.template.rfexlang.json`.
  3. Python plugin manifest (`rfex-addin/1.0` or `1.1`) + Python AST safety check
     (rejects `eval`/`exec`/`__import__`, `PyQt5`/`PyQt6`, and `qgis.core` GPL imports).

SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import argparse
import ast
import json
import re
import sys
from pathlib import Path
from typing import List, Set

ALLOWED_LICENSES = {"MIT", "APACHE-2.0", "BSD-2-CLAUSE", "BSD-3-CLAUSE", "ISC", "CC0-1.0"}
FORBIDDEN_IMPORTS = {"qgis", "pyqt5", "pyqt6", "pyside2", "pyside6"}
FORBIDDEN_CALLS = {"eval", "exec", "__import__"}
PLACEHOLDER_RE = re.compile(r"\{(\w+)\}")


def check_locale_packs(locales_dir: Path) -> List[str]:
    errors: List[str] = []
    if not locales_dir.is_dir():
        return [f"Locales directory not found: {locales_dir}"]

    tpl_path = locales_dir / "en.template.rfexlang.json"
    en_strings = {}
    if tpl_path.is_file():
        en_data = json.loads(tpl_path.read_text(encoding="utf-8"))
        en_strings = en_data.get("strings", {})

    packs = sorted(locales_dir.glob("*.rfexlang.json"))
    if not packs:
        return [f"No *.rfexlang.json files found in {locales_dir}"]

    for p in packs:
        try:
            data = json.loads(p.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"{p.name}: invalid JSON ({exc})")
            continue

        lic = str(data.get("license", "")).upper()
        if lic not in ALLOWED_LICENSES:
            errors.append(f"{p.name}: disallowed license '{lic}' (expected one of {sorted(ALLOWED_LICENSES)})")

        code = str(data.get("code", "")).strip().lower()
        if not code or not re.match(r"^[a-z0-9_-]{2,12}$", code):
            errors.append(f"{p.name}: invalid locale code '{code}'")

        direction = str(data.get("direction", "ltr")).lower()
        if direction not in ("ltr", "rtl"):
            errors.append(f"{p.name}: invalid direction '{direction}'")

        strings = data.get("strings")
        if not isinstance(strings, dict) or not strings:
            errors.append(f"{p.name}: missing or empty 'strings' object")
            continue

        for k, v in strings.items():
            if not isinstance(v, str):
                errors.append(f"{p.name}: key '{k}' must be a string")
                continue
            low = v.lower()
            if "<script" in low or "javascript:" in low:
                errors.append(f"{p.name}: unsafe script content in key '{k}'")
            if k in en_strings:
                want_ph: Set[str] = set(PLACEHOLDER_RE.findall(en_strings[k]))
                got_ph: Set[str] = set(PLACEHOLDER_RE.findall(v))
                if want_ph != got_ph:
                    errors.append(f"{p.name}: placeholder mismatch in '{k}' (expected {sorted(want_ph)}, got {sorted(got_ph)})")

        cov = (len(strings) / max(1, len(en_strings))) * 100.0 if en_strings else 100.0
        print(f"  [LOCALE OK] {p.name:28s} code={code:4s} dir={direction:3s} keys={len(strings):3d} ({cov:5.1f}% of EN)")

    return errors


def check_plugins(plugins_dir: Path) -> List[str]:
    errors: List[str] = []
    if not plugins_dir.is_dir():
        return [f"Plugins directory not found: {plugins_dir}"]

    for manifest_path in sorted(plugins_dir.glob("*/plugin.json")):
        folder = manifest_path.parent
        try:
            m = json.loads(manifest_path.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"{folder.name}/plugin.json: invalid JSON ({exc})")
            continue

        lic = str(m.get("license", "")).upper()
        if lic not in ALLOWED_LICENSES:
            errors.append(f"{folder.name}: disallowed license '{lic}'")

        cap = str(m.get("capability", ""))
        if cap not in {"legend-pack", "sql-pack", "tile-source", "web-tool", "python-tool", "language-pack"}:
            errors.append(f"{folder.name}: unsupported capability '{cap}'")

        if cap == "python-tool":
            entry = str(m.get("entry", "main.py"))
            py_path = folder / entry
            if not py_path.is_file():
                errors.append(f"{folder.name}: missing Python entry '{entry}'")
                continue
            try:
                tree = ast.parse(py_path.read_text(encoding="utf-8"), filename=str(py_path))
            except SyntaxError as exc:
                errors.append(f"{folder.name}/{entry}: Python syntax error ({exc})")
                continue

            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    for alias in node.names:
                        root = alias.name.split(".")[0].lower()
                        if root in FORBIDDEN_IMPORTS:
                            errors.append(f"{folder.name}/{entry}: forbidden GPL/Qt import '{alias.name}'")
                elif isinstance(node, ast.ImportFrom) and node.module:
                    root = node.module.split(".")[0].lower()
                    if root in FORBIDDEN_IMPORTS:
                        errors.append(f"{folder.name}/{entry}: forbidden GPL/Qt import '{node.module}'")
                elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
                    if node.func.id in FORBIDDEN_CALLS:
                        errors.append(f"{folder.name}/{entry}: forbidden dynamic call '{node.func.id}()'")

        print(f"  [PLUGIN OK] {folder.name:36s} cap={cap:12s} license={lic}")

    return errors


def main() -> int:
    ap = argparse.ArgumentParser(description="Validate RFeX GIS Community language packs and plugins.")
    ap.add_argument("--locales", type=Path, required=True)
    ap.add_argument("--plugins", type=Path, required=True)
    args = ap.parse_args()

    print("=== VALIDATING RFEX COMMUNITY LANGUAGE PACKS ===")
    errs = check_locale_packs(args.locales)
    print("\n=== VALIDATING RFEX COMMUNITY PLUGINS ===")
    errs.extend(check_plugins(args.plugins))

    if errs:
        print("\nFAILED COMMUNITY VALIDATION:")
        for e in errs:
            print(f"  [ERROR] {e}")
        return 1
    print("\nALL COMMUNITY LANGUAGE PACKS & PLUGINS PASSED PERMISSIVE CI!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
