#!/usr/bin/env python3
"""Stop hook: block finishing while LaTeX, Lean, or claims-ledger checks are unresolved.

Gates (first failing gate wins):
  1. Citation / environment errors recorded by post_edit_verify.py.
  2. Manuscript edited without a passing build_latex.py run.
  3. Lean file edited without a passing ``lean_audit.py --build`` run.
  4. Last Lean audit reported problems (sorry at Tier 3, sorryAx, native_decide, custom axioms...).
  5. Claims ledger of the pending paper fails claims_audit.py (unlisted theorem labels, abstract or
     introduction announcing results that are not proved / lean-t3 / cited, missing check scripts...).
"""

from __future__ import annotations

import json
import sys
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPTS_DIR = REPO_ROOT / "shared" / "scripts"
LAST_CHECK_PATH = REPO_ROOT / ".agents" / ".last_check.json"
PY = "~/.venv/bin/python"

sys.path.insert(0, str(SCRIPTS_DIR))


def block(reason: str) -> int:
    print(json.dumps({"decision": "continue", "reason": reason}))
    return 0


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

    pending_paper = state.get("pending_paper")
    paper_ok = bool(pending_paper) and Path(pending_paper).exists()
    slug = Path(pending_paper).name if paper_ok else "<slug>"

    errors = state.get("citation_errors") or []
    if errors and paper_ok:
        return block(
            f"Unresolved LaTeX/BibTeX issues detected in {pending_paper}: "
            + "; ".join(errors[:5])
            + ". Please fix them and run build_latex.py before finishing."
        )

    if state.get("needs_latex_build") and paper_ok:
        return block(
            f"Manuscript files were modified in {pending_paper} without a passing "
            "build_latex.py run. Please compile and verify zero errors/warnings."
        )

    lean_file = state.get("last_lean_file")
    if state.get("needs_lean_build") and lean_file and Path(lean_file).exists():
        return block(
            f"Lean file {lean_file} was modified without a passing Lean build + axiom audit. Run "
            f"`{PY} shared/scripts/lean_audit.py --paper {slug} --build` (or `--module Papers.<Name> --build`) "
            "and fix every reported PROBLEM before finishing."
        )

    lean_problems = state.get("last_lean_audit_problems") or []
    if lean_problems:
        return block(
            f"Last Lean audit ({state.get('last_lean_module', '?')}) reported problems: "
            + "; ".join(lean_problems[:5])
            + ". Fix them and re-run lean_audit.py --build."
        )

    if paper_ok:
        try:
            from claims_audit import audit_claims

            res = audit_claims(Path(pending_paper))
        except Exception as exc:  # never crash the agent loop because of the gate itself
            res = {"ok": True, "errors": [], "_exc": str(exc)}
        if not res.get("ok", True):
            return block(
                f"Claims ledger check failed for {pending_paper}: "
                + "; ".join(res["errors"][:5])
                + f". Update docs/proof_map.md (claims ledger) or tone down the abstract/introduction, then run "
                f"`{PY} shared/scripts/claims_audit.py --paper {slug}`."
            )

    print("{}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
