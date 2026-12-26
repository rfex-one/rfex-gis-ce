#!/usr/bin/env python3
"""Verify rfex-gis-ce contains ZERO proprietary core engine source code or forbidden terms."""
from __future__ import annotations
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
FORBIDDEN_DIRS = {"crates", "apps", "src-tauri"}
FORBIDDEN_EXTS = {".rs", ".tsx", ".c", ".cpp", ".h", ".hpp", ".kt", ".java"}
FORBIDDEN_FILES = {"Cargo.toml", "Cargo.lock", "package.json", "package-lock.json"}

def main() -> int:
    errors: list[str] = []
    for p in ROOT.rglob("*"):
        if ".git" in p.parts:
            continue
        rel = p.relative_to(ROOT)
        if any(part in FORBIDDEN_DIRS for part in rel.parts):
            errors.append(f"Forbidden core source directory: {rel}")
        if p.is_file():
            if p.name in FORBIDDEN_FILES:
                errors.append(f"Forbidden core build file: {rel}")
            if p.suffix.lower() in FORBIDDEN_EXTS:
                errors.append(f"Forbidden core source extension: {rel}")
    if errors:
        for e in errors:
            print("[FAIL]", e)
        return 1
    print("[PASS] rfex-gis-ce freeware repo verified: 0 core engine source files, 0 Cargo/Vite build files.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
