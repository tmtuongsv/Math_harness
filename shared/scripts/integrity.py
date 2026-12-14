#!/usr/bin/env python3
"""Tamper-evidence for the harness itself: hooks, scripts, skills, templates and AGENTS.md.

``.agents/integrity.json`` stores a SHA-256 per infrastructure file (line endings normalised). The Stop hook
compares the working tree against it, so an agent that edits its own verification tooling (by any tool,
including the shell) cannot finish silently: the change is reported and the user has to approve it.

This is *tamper-evident*, not tamper-proof: an agent with write access can also rewrite the manifest. The
protection comes from the change being surfaced to the user (Stop-hook message, ``pre_tool_guard`` prompts and
``git diff``). For hard protection mount the harness read-only or require a human commit.

Usage:
    integrity.py --check      # default; exit 1 if the tree differs from the manifest
    integrity.py --update     # approve the current tree as the new baseline (do this only after review)
    integrity.py --status
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
MANIFEST = REPO_ROOT / ".agents" / "integrity.json"
INCLUDE = (
    "AGENTS.md",
    "HARNESS_CHANGELOG.md",
    ".agents/hooks.json",
    ".agents/hooks/*.py",
    ".agents/skills/**/*",
    "shared/scripts/*.py",
    "shared/templates/**/*",
)
SKIP_PARTS = {"__pycache__"}


def _files() -> list[Path]:
    seen: set[Path] = set()
    for pat in INCLUDE:
        for p in REPO_ROOT.glob(pat):
            rel = p.relative_to(REPO_ROOT)
            if p.is_file() and not (set(rel.parts) & SKIP_PARTS) and p.suffix != ".pyc":
                seen.add(p)
    return sorted(seen)


def _digest(p: Path) -> str:
    return hashlib.sha256(p.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def current() -> dict[str, str]:
    return {p.relative_to(REPO_ROOT).as_posix(): _digest(p) for p in _files()}


def load_manifest() -> dict | None:
    if not MANIFEST.exists():
        return None
    try:
        return json.loads(MANIFEST.read_text(encoding="utf-8"))
    except Exception:
        return {"files": {}, "_unreadable": True}


def problems() -> list[str]:
    """Differences between the working tree and the approved manifest (empty list: fine or no manifest yet)."""
    m = load_manifest()
    if m is None:
        return []
    if m.get("_unreadable"):
        return [".agents/integrity.json is unreadable"]
    old = m.get("files", {})
    cur = current()
    out = [f"{k} (modified)" for k in sorted(cur) if k in old and cur[k] != old[k]]
    out += [f"{k} (added)" for k in sorted(cur) if k not in old]
    out += [f"{k} (removed)" for k in sorted(old) if k not in cur]
    return out


def update() -> int:
    data = {"generated_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "files": current()}
    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    MANIFEST.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
    print(f"Wrote {MANIFEST.relative_to(REPO_ROOT)} ({len(data['files'])} files)")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Tamper-evidence manifest for the harness infrastructure.")
    ap.add_argument("--update", action="store_true", help="Approve the current tree as the new baseline")
    ap.add_argument("--status", action="store_true")
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    if args.update:
        return update()
    m = load_manifest()
    if args.status:
        print("no manifest (run --update once after reviewing the harness)" if m is None else
              f"manifest of {len(m.get('files', {}))} files generated {m.get('generated_at', '?')}")
    ps = problems()
    if m is None:
        print("No integrity manifest; nothing to check.")
        return 0
    if ps:
        print("Harness infrastructure differs from the approved manifest:")
        for p in ps:
            print("  -", p)
        return 1
    print("Harness infrastructure matches the approved manifest.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
