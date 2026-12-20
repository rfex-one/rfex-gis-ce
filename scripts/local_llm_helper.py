#!/usr/bin/env python3
"""Collaborator-safe, zero-dependency opt-in local LLM probe & bounded helper.

Never required by any build, test, rule, or skill. When RFEX_LOCAL_LLM_URL is
unset or unreachable (1.0s timeout), exits 0 with fallback_to_frontier so
teammates without Ollama / LM Studio experience zero friction.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.request

MAX_INPUT_CHARS = 32_000
ALLOWED_TASKS = {
    "summarize-log": "Summarize the key root-cause errors and failing lines from this build/test log concisely:",
    "draft-commit": "Draft a concise Conventional Commit subject and bullet body for this git diff:",
}


def probe(base_url: str, timeout: float = 1.0) -> tuple[bool, str]:
    if not base_url:
        return False, "RFEX_LOCAL_LLM_URL not configured"
    url = base_url.rstrip("/") + "/models"
    req = urllib.request.Request(url, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            if 200 <= resp.status < 300:
                return True, "reachable"
            return False, f"HTTP {resp.status}"
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        return False, str(exc)


def run_task(base_url: str, model: str, task: str, payload_text: str) -> int:
    ok, reason = probe(base_url)
    if not ok:
        print(json.dumps({"available": False, "reason": reason, "action": "fallback_to_frontier"}))
        return 0

    clipped = payload_text[:MAX_INPUT_CHARS]
    body = json.dumps({
        "model": model,
        "temperature": 0.1,
        "messages": [
            {"role": "system", "content": "You are a concise, accurate software engineering log and diff assistant."},
            {"role": "user", "content": f"{ALLOWED_TASKS[task]}\n\n{clipped}"},
        ],
    }).encode("utf-8")
    req = urllib.request.Request(
        base_url.rstrip("/") + "/chat/completions",
        data=body,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30.0) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            text = data["choices"][0]["message"]["content"]
            print(json.dumps({"available": True, "model": model, "task": task, "output": text}))
            return 0
    except (urllib.error.URLError, TimeoutError, KeyError, OSError, json.JSONDecodeError) as exc:
        print(json.dumps({"available": False, "reason": str(exc), "action": "fallback_to_frontier"}))
        return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Opt-in local LLM probe & mechanical helper (auto-fallbacks cleanly)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("probe", help="Check if optional local endpoint is reachable (always exits 0).")
    p_run = sub.add_parser("run", help="Run a bounded mechanical task from stdin with automatic fallback.")
    p_run.add_argument("--task", choices=sorted(ALLOWED_TASKS.keys()), required=True)

    args = ap.parse_args()
    base_url = os.environ.get("RFEX_LOCAL_LLM_URL", "").strip()
    model = os.environ.get("RFEX_LOCAL_LLM_MODEL", "qwen2.5-coder:7b").strip()

    if args.cmd == "probe":
        ok, reason = probe(base_url)
        print(json.dumps({
            "available": ok,
            "endpoint": base_url or None,
            "reason": reason,
            "action": "use_local_optional" if ok else "fallback_to_frontier",
        }))
        return 0

    text = sys.stdin.read()
    return run_task(base_url, model, args.task, text)


if __name__ == "__main__":
    raise SystemExit(main())
