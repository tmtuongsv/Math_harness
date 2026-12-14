#!/usr/bin/env python3
"""Stop hook: block finishing while any active paper has unresolved LaTeX, Lean, claims,
attribution, or bibliography checks.

Per-paper state lives in ``papers/<slug>/.harness_state.json`` (keyed by content hashes), so:
  - edits made through the shell / scripts (bypassing write_file|edit_file) are detected by
    hash mismatch or git dirty status;
  - multiple papers edited in parallel never overwrite each other's state.

Infrastructure gate (before the per-paper gates): the harness files must match ``.agents/integrity.json``
(see ``shared/scripts/integrity.py``); a changed hook/script/skill/template must be surfaced to the user.

Retries: a failing check blocks up to ``HARNESS_STOP_MAX_BLOCKS`` (default 3) consecutive times for the same
problem (``continuationActive`` no longer allows an immediate pass). After that the stop is allowed, the problem
is appended to ``stop_gate_unresolved`` in ``.agents/.last_check.json`` and logged to stderr.

Gates checked per active paper (first failing gate wins):
  1. Citation / environment errors (check_citations.py).
  2. Manuscript content hash differs from last clean build_latex.py run.
  3. Lean module content hash differs from last clean lean_audit.py --build run, or last Lean
     audit reported problems (sorry at Tier 3, sorryAx, native_decide, custom axioms...).
  4. Claims ledger fails claims_audit.py.
  5. Theorem-level citations fail attribution_audit.py.
  6. Cited BibTeX entries not verified in cached verify_bib.py output (offline, no network).
"""

from __future__ import annotations

import datetime as dt
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPTS_DIR = REPO_ROOT / "shared" / "scripts"
LAST_CHECK_PATH = REPO_ROOT / ".agents" / ".last_check.json"
PY = "~/.venv/bin/python"
MAX_BLOCKS = max(1, int(os.environ.get("HARNESS_STOP_MAX_BLOCKS", "3") or 3))
RETRY_WINDOW_S = 1800

sys.path.insert(0, str(SCRIPTS_DIR))


def load_gstate() -> dict:
    if LAST_CHECK_PATH.exists():
        try:
            return json.loads(LAST_CHECK_PATH.read_text(encoding="utf-8"))
        except Exception:
            return {}
    return {}


def clear_active(gstate: dict, passed: list[Path]) -> None:
    """Drop papers that passed every gate from the active registry (they are done until edited again)."""
    if not passed or not LAST_CHECK_PATH.parent.exists():
        return
    done = {str(p.resolve()) for p in passed}
    keep = []
    for raw in gstate.get("active_papers") or []:
        try:
            if str(Path(raw).resolve()) not in done:
                keep.append(raw)
        except Exception:
            keep.append(raw)
    changed = keep != (gstate.get("active_papers") or [])
    pend = gstate.get("pending_paper")
    if pend:
        try:
            if str(Path(pend).resolve()) in done:
                gstate.pop("pending_paper", None)
                changed = True
        except Exception:
            pass
    if changed:
        gstate["active_papers"] = keep
        LAST_CHECK_PATH.write_text(json.dumps(gstate, indent=2), encoding="utf-8", newline="\n")


def save_gstate(gstate: dict) -> None:
    if LAST_CHECK_PATH.parent.exists():
        LAST_CHECK_PATH.write_text(json.dumps(gstate, indent=2), encoding="utf-8", newline="\n")


def gate_decision(key: str, reason: str, payload: dict, gstate: dict) -> str | None:
    """Count consecutive blocks for the same problem. Returns the text to block with, or None to give up."""
    now = time.time()
    blocks = gstate.setdefault("stop_blocks", {})
    rec = blocks.get(key) or {}
    continuing = bool(payload.get("continuationActive")) and bool(rec) and now - rec.get("t", 0) < RETRY_WINDOW_S
    n = rec.get("n", 0) + 1 if continuing else 1
    if n > MAX_BLOCKS:
        blocks.pop(key, None)
        unresolved = gstate.setdefault("stop_gate_unresolved", [])
        unresolved.append({"key": key, "reason": reason[:600], "at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")})
        del unresolved[:-20]
        save_gstate(gstate)
        print(f"[stop_gate] giving up after {MAX_BLOCKS} attempts; unresolved: {reason}", file=sys.stderr)
        return None
    blocks[key] = {"n": n, "t": now}
    save_gstate(gstate)
    tail = (
        f" [stop-gate attempt {n}/{MAX_BLOCKS}"
        + ("; LAST attempt: if you still cannot fix this, say plainly in your final message that this check is unresolved" if n == MAX_BLOCKS else "")
        + "]"
    )
    return reason + tail


def allow() -> int:
    print("{}")
    return 0


def block(reason: str) -> int:
    print(json.dumps({"decision": "continue", "reason": reason}))
    return 0


def git_dirty_papers() -> set[Path] | None:
    """Papers with uncommitted changes in manuscript/, literature/, docs/ or code/.

    Returns ``None`` (unknown) when git is unavailable, times out or fails, so the caller can fall back to
    a conservative selection instead of silently treating every paper as clean.
    """
    try:
        proc = subprocess.run(
            ["git", "status", "--porcelain", "-uall", "papers"],
            cwd=str(REPO_ROOT),
            capture_output=True,
            text=True,
            timeout=15,
            check=False,
        )
        if proc.returncode != 0:
            return None
    except Exception:
        return None
    dirty: set[Path] = set()
    papers_root = (REPO_ROOT / "papers").resolve()
    for line in proc.stdout.splitlines():
        if len(line) < 4:
            continue
        rel = line[3:].strip().strip('"')
        parts = Path(rel).parts
        if len(parts) >= 3 and parts[0] == "papers" and parts[2] in {"manuscript", "literature", "docs", "code"}:
            cand = papers_root / parts[1]
            if cand.is_dir():
                dirty.add(cand)
    return dirty


def check_paper(paper_dir: Path) -> str | None:
    from paper_state import freshness, load_state

    slug = paper_dir.name
    st = load_state(paper_dir)
    fr = freshness(paper_dir)

    # 1. Live citation/environment check (catches shell edits too; fail-closed)
    try:
        from check_citations import audit_paper

        cit = audit_paper(paper_dir)
        cit_errors = cit["bib_errors"] + cit["citation_errors"] + cit["env_errors"]
    except Exception as exc:
        return f"Stop hook error running check_citations for {slug}: {exc}"
    if cit_errors:
        return (
            f"Unresolved LaTeX/BibTeX issues in {slug}: "
            + "; ".join(cit_errors[:5])
            + f". Fix them and run `{PY} shared/scripts/build_latex.py --paper {slug}`."
        )

    # 2. LaTeX freshness (hash-based)
    if not fr["latex_fresh"]:
        return (
            f"Manuscript files in {slug} changed (hash {fr['manuscript_hash']}) without a passing "
            f"build_latex.py run. Run `{PY} shared/scripts/build_latex.py --paper {slug}`."
        )

    # 3. Lean freshness & problems (hash-based)
    if fr["lean_hash"] is not None:
        if fr["lean_problems"]:
            return (
                f"Last Lean audit for {slug} ({fr['lean_module']}) reported problems: "
                + "; ".join(fr["lean_problems"][:5])
                + f". Fix them and run `{PY} shared/scripts/lean_audit.py --paper {slug} --build`."
            )
        if not fr["lean_fresh"]:
            return (
                f"Lean files for {slug} ({fr['lean_module']}, hash {fr['lean_hash']}) changed without a passing "
                f"Lean build + axiom audit. Run `{PY} shared/scripts/lean_audit.py --paper {slug} --build`."
            )

    # 4. Claims ledger (fail-closed)
    try:
        from claims_audit import audit_claims

        res = audit_claims(paper_dir)
    except Exception as exc:
        return f"Stop hook error running claims_audit for {slug}: {exc}"
    if not res.get("ok", True):
        return (
            f"Claims ledger check failed for {slug}: "
            + "; ".join(res["errors"][:5])
            + f". Update docs/proof_map.md or tone down abstract/intro, then run "
            f"`{PY} shared/scripts/claims_audit.py --paper {slug}`."
        )

    # 5. Theorem-level attribution ledger (fail-closed)
    try:
        from attribution_audit import audit_attributions

        att = audit_attributions(paper_dir)
    except Exception as exc:
        return f"Stop hook error running attribution_audit for {slug}: {exc}"
    if not att.get("ok", True):
        return (
            f"Attribution ledger check failed for {slug}: "
            + "; ".join(att["errors"][:5])
            + ". Update docs/lit_matrix.md and run "
            f"`{PY} shared/scripts/attribution_audit.py --paper {slug}`."
        )

    # 6. Offline bibliography verification (fail-closed)
    try:
        from verify_bib import offline_problems

        bib_problems = offline_problems(paper_dir)
    except Exception as exc:
        return f"Stop hook error running verify_bib offline check for {slug}: {exc}"
    if bib_problems:
        return (
            f"Unverified bibliography entries in {slug}: "
            + "; ".join(bib_problems[:6])
            + f". Run `{PY} shared/scripts/verify_bib.py --paper {slug}` (needs network); fix mismatches, "
            "or after a genuine human check record it with `--mark-manual KEY --note '...'`."
        )

    return None


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except Exception:
        return allow()

    if payload.get("terminationReason") not in {None, "", "NO_TOOL_CALL"}:
        return allow()

    from paper_state import lean_modified_since_check, paper_dirs, state_path

    gstate = load_gstate()

    # 0. Harness infrastructure must match the approved manifest (fail closed if the check itself breaks)
    try:
        from integrity import problems as integrity_problems

        ip = integrity_problems()
    except Exception as exc:
        ip = [f"integrity check could not run: {exc}"]
    if ip:
        shown = "; ".join(ip[:8]) + (f"; ... (+{len(ip) - 8} more)" if len(ip) > 8 else "")
        reason = (
            f"Harness infrastructure changed since the last approved manifest: {shown}. Tell the user exactly what "
            f"changed and why; only after the user confirms, run `{PY} shared/scripts/integrity.py --update`."
        )
        text = gate_decision("__integrity__|" + hashlib.sha1(reason.encode()).hexdigest()[:8], reason, payload, gstate)
        if text is not None:
            return block(text)

    all_papers = paper_dirs()
    by_resolved = {p.resolve(): p for p in all_papers}

    active: set[Path] = set()
    dirty = git_dirty_papers()
    if dirty is None:
        # git unknown: stay conservative and gate every paper that has recorded verification state
        active |= {p.resolve() for p in all_papers if state_path(p).exists()}
    else:
        active |= {p.resolve() for p in dirty}

    registered = list(gstate.get("active_papers") or [])
    if gstate.get("pending_paper"):
        registered.append(gstate["pending_paper"])
    for raw in registered:
        try:
            cand = Path(raw).resolve()
        except Exception:
            continue
        if cand in by_resolved:
            active.add(cand)

    # Lean sources live outside the repo: catch shell edits via mtimes against the last Lean audit
    for p in all_papers:
        if lean_modified_since_check(p):
            active.add(p.resolve())

    # Only gate papers currently being worked on
    candidates = [by_resolved[r] for r in sorted(active) if r in by_resolved]

    passed: list[Path] = []
    for pdir in candidates:
        reason = check_paper(pdir)
        if reason:
            clear_active(gstate, passed)
            text = gate_decision(f"{pdir.name}|" + hashlib.sha1(reason.encode()).hexdigest()[:8], reason, payload, gstate)
            return block(text) if text is not None else allow()
        passed.append(pdir)
    clear_active(gstate, passed)

    # Fallback: Lean edits outside any paper module (e.g. SharedProb) flagged by the post-edit hook
    gstate = load_gstate()
    lean_file = gstate.get("last_lean_file")
    if gstate.get("needs_lean_build") and lean_file and Path(lean_file).exists():
        stem = Path(lean_file).stem
        module = f"Papers.{stem}" if Path(lean_file).parent.name == "Papers" else "<Module>"
        reason = (
            f"Lean file {lean_file} was modified without a passing Lean build + axiom audit. "
            f"Run `{PY} shared/scripts/lean_audit.py --module {module} --build`."
        )
        text = gate_decision("__lean_flag__|" + hashlib.sha1(reason.encode()).hexdigest()[:8], reason, payload, gstate)
        return block(text) if text is not None else allow()

    if gstate.get("stop_blocks"):
        gstate["stop_blocks"] = {}
        save_gstate(gstate)
    return allow()


if __name__ == "__main__":
    raise SystemExit(main())
