#!/usr/bin/env python3
"""Interactive human signoff for Lean 4 theorem statements (HARNESS v3, Task 4).

Usage (must be run by a human in a real interactive terminal for signing):
    signoff.py --paper <slug> --label <label> [--note "..."]
    signoff.py --paper <slug> --list
    signoff.py --paper <slug> --revoke <label>

Signing refuses any non-TTY stdin/stdout with exit code 3 (no environment variable or CLI flag
bypasses this check). Signatures are stored in ``papers/<slug>/docs/human_signoff.json`` (committed
to git as an audit record; hand-edits are guarded by ``pre_tool_guard.py``).
"""

from __future__ import annotations

import argparse
import datetime as dt
import getpass
import hashlib
import json
import sys
from pathlib import Path

from check_citations import resolve_paper_dir
from claims_audit import (
    DEFAULT_PREFIXES,
    audit_claims,
    audit_hypotheses,
    extract_claim_contexts,
    extract_claim_statements,
    load_human_signoffs,
    normalize_statement,
    parse_hypotheses,
    parse_ledger,
)
from lean_statement import inspect_lean_statements
from paper_state import DEFAULT_LEAN_ROOT, lean_module


def signoff_path(paper_dir: Path) -> Path:
    return paper_dir / "docs" / "human_signoff.json"


def confirmation_code(label: str, statement_hash: str, context_hash: str, lean_statement_hash: str) -> str:
    payload = f"{label}|{statement_hash}|{context_hash}|{lean_statement_hash}"
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:8]


def record_signoff(
    paper_dir: Path,
    label: str,
    hashes: dict[str, str],
    signer: str,
    note: str = "",
    lean_symbols: list[str] | None = None,
) -> dict:
    """Internal helper to write a signoff entry to ``docs/human_signoff.json``.

    NOTE: This function intentionally does NOT check TTY and is exposed ONLY for automated
    unit tests (``verify_patches_3.py``) and internal use by the interactive CLI after TTY and
    confirmation-code checks have passed. Agents must never call this function on real papers.
    """
    p = signoff_path(paper_dir)
    p.parent.mkdir(parents=True, exist_ok=True)
    if p.exists():
        try:
            data = json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            data = {"version": 1, "signoffs": {}}
    else:
        data = {"version": 1, "signoffs": {}}
    data.setdefault("version", 1)
    signoffs = data.setdefault("signoffs", {})
    entry = {
        "statement_hash": hashes["statement_hash"],
        "context_hash": hashes["context_hash"],
        "lean_statement_hash": hashes["lean_statement_hash"],
        "lean_symbols": list(lean_symbols or []),
        "signer": signer,
        "note": note,
        "signed_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
    }
    signoffs[label] = entry
    p.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
    return entry


def revoke_signoff(paper_dir: Path, label: str) -> bool:
    p = signoff_path(paper_dir)
    if not p.exists():
        return False
    data = json.loads(p.read_text(encoding="utf-8"))
    signoffs = data.get("signoffs") or {}
    if label not in signoffs:
        return False
    del signoffs[label]
    p.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
    return True


def _list_signoffs(paper_dir: Path) -> int:
    res = audit_claims(paper_dir, strict=False)
    sinfo = res.get("signoffs") or {"valid": 0, "required": 0, "details": []}
    print(f"Paper: {paper_dir.name} | Signoffs: {sinfo['valid']}/{sinfo['required']}")
    if not sinfo["details"]:
        print("  (no claims require Lean signoff)")
    for d in sinfo["details"]:
        who = f" by {d['signer']} at {d['signed_at']}" if d.get("signer") else ""
        print(f"  - {d['label']:24s} [{d['status']}]{who}")
    all_so = load_human_signoffs(paper_dir)
    r_lean_set = {d["label"] for d in sinfo["details"]}
    extras = sorted(set(all_so) - r_lean_set)
    for lbl in extras:
        rec = all_so[lbl]
        print(f"  - {lbl:24s} [extra] by {rec.get('signer')} at {rec.get('signed_at')}")
    return 0


def _interactive_sign(paper_dir: Path, label: str, note: str) -> int:
    # 1. Hard TTY gate — no bypass flag or env var.
    if not (sys.stdin.isatty() and sys.stdout.isatty()):
        print(
            "ERROR: signoff.py must be run by a human in an interactive terminal (TTY required on stdin and stdout). "
            "Agents cannot sign Lean statements.",
            file=sys.stderr,
        )
        return 3

    # 2. Verify claim is in R_lean and has Lean symbols.
    res = audit_claims(paper_dir, strict=False)
    r_lean = set(res.get("r_lean") or [])
    proof_map = paper_dir / "docs" / "proof_map.md"
    rows, _errs, _hh = parse_ledger(proof_map.read_text(encoding="utf-8")) if proof_map.exists() else ([], [], False)
    ledger = {r["label"]: r for r in rows}
    row = ledger.get(label)
    if label not in r_lean or not row or not row.get("lean"):
        print(
            f"ERROR: `{label}` is not in R_lean (must be `lean-t3` or in abstract `% claims:` with a Lean symbol).",
            file=sys.stderr,
        )
        return 1

    # 3. Refuse if Table A (nonvacuity) of this claim has errors (H6-H8, H10, H15).
    statements = extract_claim_statements(paper_dir, DEFAULT_PREFIXES)
    contexts = extract_claim_contexts(paper_dir, DEFAULT_PREFIXES)
    hyp_path = paper_dir / "docs" / "hypotheses.md"
    table_a_rows: list[dict] = []
    table_b_rows: list[dict] = []
    if hyp_path.exists():
        hyp_audit = audit_hypotheses(paper_dir, {label}, statements, contexts, strict=False)
        a_errs = [e for e in hyp_audit["errors"] if f"hypotheses[nonvacuity] `{label}`" in e]
        if a_errs:
            print(f"ERROR: cannot sign `{label}` while Table A (non-vacuity) has errors:", file=sys.stderr)
            for e in a_errs:
                print(f"  - {e}", file=sys.stderr)
            return 1
        ta, tb, _perrs = parse_hypotheses(hyp_path.read_text(encoding="utf-8"))
        table_a_rows = [r for r in ta if r["claim"] == label]
        table_b_rows = [r for r in tb if r["claim"] == label]

    mod = lean_module(paper_dir)
    if not mod:
        print("ERROR: no Lean module declared in paper AGENTS.md.", file=sys.stderr)
        return 1
    linfo = inspect_lean_statements(mod, row["lean"], DEFAULT_LEAN_ROOT)
    if linfo["errors"] or not linfo["hash"]:
        print("ERROR: cannot inspect Lean statements:", file=sys.stderr)
        for e in linfo["errors"]:
            print(f"  - {e}", file=sys.stderr)
        return 1

    sh = (statements.get(label) or {}).get("hash") or ""
    ch = (contexts.get(label) or {}).get("ctx") or ""
    lh = linfo["hash"]
    if not sh or not ch:
        print(f"ERROR: missing LaTeX statement/context hash for `{label}`.", file=sys.stderr)
        return 1

    # 4. Display LaTeX statement, Lean signatures/definitions, and hypotheses tables side-by-side.
    print("=" * 72)
    print(f"HUMAN SIGNOFF REVIEW — {paper_dir.name} :: {label}")
    print("=" * 72)
    print("\n[A] Normalized LaTeX statement:")
    print("  " + normalize_statement((statements.get(label) or {}).get("body", "")))
    print(f"  (statement_hash={sh}, context_hash={ch})")

    print("\n[B] Lean signatures:")
    for m in linfo["matched"]:
        print(f"  - {m['name']} ({Path(m['file']).name}):")
        print(f"      {m['signature']}")
    if linfo["definitions"]:
        print("\n[B2] Lean definitions in module:")
        for d in linfo["definitions"][:12]:
            print(f"  - {d['name'] or d['kind']}: {d['body'][:160]}")
        if len(linfo["definitions"]) > 12:
            print(f"  ... (+{len(linfo['definitions']) - 12} more definitions)")
    print(f"  (lean_statement_hash={lh})")

    print("\n[C] Non-vacuity & Hypothesis ablation (docs/hypotheses.md):")
    if table_a_rows:
        for r in table_a_rows:
            print(f"  Non-vacuity: {r['evidence']} ({r['notes']})")
    else:
        print("  Non-vacuity: (none recorded)")
    if table_b_rows:
        for r in table_b_rows:
            print(f"  Ablation `{r['hypothesis']}`: verdict={r['verdict']} evidence={r['evidence'] or '—'} decision={r['decision'] or '—'}")
    else:
        print("  Ablation: (none recorded)")

    # 5. Checklist questions
    print("\n[Checklist]")
    print("  1. Do all hypotheses match one-by-one between LaTeX and Lean?")
    print("  2. Was any hypothesis silently dropped, strengthened, or weakened?")
    print("  3. Do the Lean definitions (measure, convergence, integrability, ...) match the paper's concepts?")

    # 6. Confirmation code prompt
    code = confirmation_code(label, sh, ch, lh)
    print(f"\nConfirmation code: {code}")
    try:
        typed = input("Type the confirmation code exactly to sign (anything else aborts): ").strip()
    except EOFError:
        print("Aborted (EOF).", file=sys.stderr)
        return 1
    if typed != code:
        print("Confirmation code did not match. Signoff NOT recorded.", file=sys.stderr)
        return 1

    signer = getpass.getuser()
    if not note:
        try:
            note = input("Optional short note (Enter to skip): ").strip()
        except EOFError:
            note = ""

    entry = record_signoff(
        paper_dir,
        label,
        {"statement_hash": sh, "context_hash": ch, "lean_statement_hash": lh},
        signer=signer,
        note=note,
        lean_symbols=row["lean"],
    )
    print(f"Recorded signoff for `{label}` by {entry['signer']} at {entry['signed_at']} -> {signoff_path(paper_dir)}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Interactive human signoff for Lean 4 theorem statements.")
    ap.add_argument("--paper", required=True, help="Paper slug or directory path")
    ap.add_argument("--label", help="Claim label to sign (e.g. thm:main)")
    ap.add_argument("--note", default="", help="Optional signoff note")
    ap.add_argument("--list", action="store_true", help="List signoff statuses for the paper")
    ap.add_argument("--revoke", metavar="LABEL", help="Remove an existing signoff")
    args = ap.parse_args()

    paper_dir = resolve_paper_dir(args.paper)
    if args.list:
        return _list_signoffs(paper_dir)
    if args.revoke:
        ok = revoke_signoff(paper_dir, args.revoke)
        print(f"Revoked signoff for `{args.revoke}`." if ok else f"No signoff found for `{args.revoke}`.")
        return 0 if ok else 1
    if not args.label:
        ap.error("provide --label <label>, --list, or --revoke <label>")
    return _interactive_sign(paper_dir, args.label, args.note)


if __name__ == "__main__":
    raise SystemExit(main())
