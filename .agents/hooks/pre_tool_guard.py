#!/usr/bin/env python3
"""PreToolUse hook: ask before the agent edits harness infrastructure or hand-edits verification state.

Protected (decision ``force_ask`` — always prompts even with cached "Always Allow"):
  * ``shared/templates/``, ``shared/scripts/``, ``.agents/`` and the root ``AGENTS.md`` (the verification
    tooling and policy) - only once papers exist, so initial setup stays frictionless;
  * ``papers/*/.harness_state.json`` and ``papers/*/literature/bib_verification.json``: these record what the
    scripts verified and must be written by the scripts, never by hand.

Paths are resolved (relative paths, ``..`` and symlinks) before matching. Shell edits cannot be intercepted
by name here; they are caught afterwards by ``integrity.py`` (Stop hook) and the per-paper content hashes.
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
PROTECTED = (
    ("shared/templates", REPO_ROOT / "shared" / "templates"),
    ("shared/scripts", REPO_ROOT / "shared" / "scripts"),
    (".agents", REPO_ROOT / ".agents"),
    ("AGENTS.md", REPO_ROOT / "AGENTS.md"),
)
STATE_FILES = {".harness_state.json", "bib_verification.json", "human_signoff.json"}


def resolve_target(raw: str, cwd: str | None) -> Path:
    p = Path(os.path.expanduser(raw))
    if p.is_absolute():
        return p.resolve()
    for base in (Path(cwd) if cwd else Path.cwd(), REPO_ROOT):
        cand = base / p
        if cand.exists() or cand.parent.exists():
            return cand.resolve()
    return (REPO_ROOT / p).resolve()


def under(p: Path, root: Path) -> bool:
    try:
        p.relative_to(root.resolve())
        return True
    except ValueError:
        return False


def respond(decision: str, reason: str | None = None) -> int:
    out = {"decision": decision}
    if reason:
        out["reason"] = reason
    print(json.dumps(out))
    return 0


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except Exception:
        return respond("allow")

    if os.environ.get("HARNESS_ALLOW_TEMPLATE_EDIT") == "1" or os.environ.get("HARNESS_ALLOW_HARNESS_EDIT") == "1":
        return respond("allow")

    args = (payload.get("toolCall") or {}).get("args") or {}
    target_path = str(args.get("Path") or args.get("path") or "")
    if not target_path:
        return respond("allow")
    normalized = target_path.replace("\\", "/")
    try:
        resolved = resolve_target(target_path, payload.get("cwd"))
    except Exception:
        resolved = None

    if resolved is not None and resolved.name in STATE_FILES and "papers" in resolved.parts:
        return respond(
            "force_ask",
            f"'{resolved.name}' records what the verification scripts checked and must not be edited by hand. "
            "Re-run the script that owns it (build_latex / lean_audit / verify_bib / run_py_check) instead.",
        )

    matched = None
    for name, root in PROTECTED:
        if (resolved is not None and (under(resolved, root) or resolved == root.resolve())) or f"/{name}/" in normalized:
            matched = name
            break
    if matched is not None:
        papers_dir = REPO_ROOT / "papers"
        has_papers = papers_dir.exists() and any(p.is_dir() for p in papers_dir.iterdir())
        if has_papers:
            return respond(
                "force_ask",
                f"Target '{target_path}' is inside protected harness path '{matched}'. Confirm you intend to modify "
                "the harness infrastructure (not a paper under papers/); afterwards the Stop hook will require the "
                "user to approve the change via integrity.py --update.",
            )
    return respond("allow")


if __name__ == "__main__":
    raise SystemExit(main())
