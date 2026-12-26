"""RFeX Community Python Plugin SDK (`rfex_sdk.py`) — MIT License.

Independent, zero-dependency helper that gives telecom RF engineers a 5-line,
PyQt-free, GPL-free bridge between RFeX GIS Community Edition, standalone CLI/Jupyter,
QGIS Processing wrappers, and ArcGIS Python Toolboxes (.pyt).

Copyright (c) 2026 Sithu Hein · RFeX Experience Platform (https://rfex.app)
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional


def _cli_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--input", dest="input_path", default=None)
    parser.add_argument("--params", dest="params_path", default=None)
    parser.add_argument("--out", dest="out_dir", default=None)
    args, _ = parser.parse_known_args()
    return args


def input_parquet_path() -> str:
    """Return the active Apache Parquet dataset path (or CLI --input fallback)."""
    p = os.environ.get("RFEX_INPUT_PARQUET")
    if p:
        return p
    args = _cli_args()
    if args.input_path:
        return args.input_path
    return os.environ.get("RFEX_INPUT_CSV", "")


def output_dir() -> Path:
    """Return the output directory where GeoJSON, styles, tables, and charts are written."""
    p = os.environ.get("RFEX_OUT_DIR") or _cli_args().out_dir or "."
    out = Path(p)
    out.mkdir(parents=True, exist_ok=True)
    return out


def params() -> Dict[str, Any]:
    """Load structured UI form parameters from RFEX_PARAMS_JSON (or CLI --params)."""
    p = os.environ.get("RFEX_PARAMS_JSON") or _cli_args().params_path
    if not p or not os.path.exists(p):
        return {}
    try:
        with open(p, "r", encoding="utf-8") as fh:
            data = json.load(fh)
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def hardware() -> Dict[str, Any]:
    """Return active RFeX Adaptive Hardware Governor profile (CPU / GPU / NPU)."""
    return {
        "mode": os.environ.get("RFEX_PERF_MODE", "balanced"),
        "threads": int(os.environ.get("RFEX_THREADS", "4") or "4"),
        "gpu_adapter": os.environ.get("RFEX_GPU_ADAPTER", "WebGL2"),
        "gpu_discrete": os.environ.get("RFEX_GPU_DISCRETE", "0") == "1",
        "npu_available": os.environ.get("RFEX_NPU_AVAILABLE", "0") == "1",
        "npu_device": os.environ.get("RFEX_NPU_DEVICE", "None"),
        "onnx_provider": os.environ.get("RFEX_ONNX_PROVIDER", "CPUExecutionProvider"),
    }


def load_cells(engine: str = "auto") -> Any:
    """Read active RFeX cell layers via zero-copy Apache Parquet (or CSV fallback).

    Parameters
    ----------
    engine : 'auto' | 'pandas' | 'polars' | 'records'
        Select preferred DataFrame library. Defaults to 'auto' (pandas if installed,
        else polars, else list[dict]).
    """
    pq = input_parquet_path()
    csv_path = os.environ.get("RFEX_INPUT_CSV", "")

    if engine in ("auto", "pandas"):
        try:
            import pandas as pd  # type: ignore

            if pq and pq.lower().endswith(".parquet") and os.path.exists(pq):
                return pd.read_parquet(pq)
            if csv_path and os.path.exists(csv_path):
                return pd.read_csv(csv_path)
            if pq and os.path.exists(pq):
                return pd.read_csv(pq)
        except Exception:
            if engine == "pandas":
                raise

    if engine in ("auto", "polars"):
        try:
            import polars as pl  # type: ignore

            if pq and pq.lower().endswith(".parquet") and os.path.exists(pq):
                return pl.read_parquet(pq)
            if csv_path and os.path.exists(csv_path):
                return pl.read_csv(csv_path)
        except Exception:
            if engine == "polars":
                raise

    # Pure-Python CSV fallback (zero dependencies)
    import csv as _csv

    src = csv_path if (csv_path and os.path.exists(csv_path)) else pq
    if not src or not os.path.exists(src):
        return []
    with open(src, "r", encoding="utf-8", newline="") as fh:
        return list(_csv.DictReader(fh))


def emit_layer(
    features: Iterable[Dict[str, Any]],
    name: str = "Community RF Plugin Layer",
    style: Optional[Dict[str, Any]] = None,
) -> Path:
    """Emit a standard GeoJSON FeatureCollection (+ optional MapCanvas style hint)."""
    out = output_dir()
    fc = {
        "type": "FeatureCollection",
        "name": name,
        "features": list(features),
    }
    gj_path = out / "output.geojson"
    with open(gj_path, "w", encoding="utf-8") as fh:
        json.dump(fc, fh, ensure_ascii=False)

    if style is not None:
        st_payload = {"name": name, **style}
        with open(out / "output_style.json", "w", encoding="utf-8") as fh:
            json.dump(st_payload, fh, ensure_ascii=False, indent=2)
    return gj_path


def emit_table(rows: Any) -> Path:
    """Emit a tabular summary to RFeX Table Browser & Office Export (`output_table.json`)."""
    out = output_dir()
    if hasattr(rows, "to_dict"):
        try:
            records = rows.to_dict(orient="records")
        except TypeError:
            records = rows.to_dicts()
    elif hasattr(rows, "to_dicts"):
        records = rows.to_dicts()
    else:
        records = list(rows)
    tb_path = out / "output_table.json"
    with open(tb_path, "w", encoding="utf-8") as fh:
        json.dump(records, fh, ensure_ascii=False, indent=2, default=str)
    return tb_path


def emit_chart(fig: Any, filename: str = "plugin_chart.png", dpi: int = 150) -> Path:
    """Save a Matplotlib figure into RFeX Analytics Gallery & Office Inbox."""
    out = output_dir()
    safe = "".join(ch if (ch.isalnum() or ch in "._-") else "_" for ch in filename)
    if not safe.lower().endswith((".png", ".svg")):
        safe += ".png"
    target = out / safe
    fig.savefig(target, dpi=dpi, bbox_inches="tight")
    return target
