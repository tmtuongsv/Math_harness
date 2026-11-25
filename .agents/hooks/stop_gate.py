#!/usr/bin/env python3
"""Stop hook: remind agent to resolve LaTeX/citation issues before finishing."""

from __future__ import annotations

import json
import sys
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[2]
LAST_CHECK_PATH = REPO_ROOT / ".agents" / ".last_check.json"


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except Exception:
        print("{}")
        return 0

    if payload.get("continuationActive"):
        print("{}")
        return 0

    if payload.get("terminationReason") not in {None, "", "NO_TOOL_CALL"}:
        print("{}")
        return 0

    if not LAST_CHECK_PATH.exists():
        print("{}")
        return 0

    try:
        state = json.loads(LAST_CHECK_PATH.read_text(encoding="utf-8"))
    except Exception:
        print("{}")
        return 0

    errors = state.get("citation_errors") or []
    pending_paper = state.get("pending_paper")
    if errors and pending_paper and Path(pending_paper).exists():
        print(
            json.dumps(
                {
                    "decision": "continue",
                    "reason": (
                        f"Unresolved LaTeX/BibTeX issues detected in {pending_paper}: "
                        + "; ".join(errors[:5])
                        + ". Please fix them and run build_latex.py before finishing."
                    ),
                }
            )
        )
        return 0

    if state.get("needs_latex_build") and pending_paper and Path(pending_paper).exists():
        print(
            json.dumps(
                {
                    "decision": "continue",
                    "reason": (
                        f"Manuscript files were modified in {pending_paper} without a passing "
                        "build_latex.py run. Please compile and verify zero errors/warnings."
                    ),
                }
            )
        )
        return 0

    print("{}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
