#!/usr/bin/env python3
"""PreToolUse hook: guard shared templates from accidental edits during paper writing."""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except Exception:
        print(json.dumps({"decision": "allow"}))
        return 0

    if os.environ.get("HARNESS_ALLOW_TEMPLATE_EDIT") == "1":
        print(json.dumps({"decision": "allow"}))
        return 0

    tool_call = payload.get("toolCall") or {}
    args = tool_call.get("args") or {}
    target_path = str(args.get("Path") or args.get("path") or "")
    normalized = target_path.replace("\\", "/")

    if "/shared/templates/" in normalized:
        repo_root = Path(__file__).resolve().parents[2]
        papers_dir = repo_root / "papers"
        has_papers = papers_dir.exists() and any(p.is_dir() for p in papers_dir.iterdir())
        if has_papers:
            print(
                json.dumps(
                    {
                        "decision": "ask",
                        "reason": (
                            f"Target '{target_path}' is inside shared/templates/. "
                            "Confirm you intend to modify the shared template rather than a specific paper under papers/."
                        ),
                    }
                )
            )
            return 0

    print(json.dumps({"decision": "allow"}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
