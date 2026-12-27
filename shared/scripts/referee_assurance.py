#!/usr/bin/env python3
"""Per-claim assurance levels (L0–L4, R3) and dependency-graph risk scoring / escalation shortlist (R8).

Levels computed deterministically from disk evidence:
  L0: No valid review evidence.
  L1: Valid review event on current manuscript hash (non-forced, canary not missed).
  L2: >= 2 independent model families AND a valid blind review event on current manuscript hash.
  L3: L2 + passing Python check OR Lean Tier 2/3 audited with zero sorryAx.
  L4: L3 + valid human signoff recorded in docs/human_signoff.json.

Usage:
    referee_assurance.py --paper <slug>             # Markdown residual-risk table + human shortlist
    referee_assurance.py --paper <slug> --json      # JSON report
    referee_assurance.py --paper <slug> --check     # exit 1 if any headline claim < L2 (or < L3 with --submit)
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from check_citations import resolve_paper_dir
from claims_audit import CLAIMS_TAG_RE, extract_claim_contexts, parse_ledger
from paper_state import load_state, manuscript_hash
from referee_findings import load_findings


def _abstract_claims(paper_dir: Path) -> set[str]:
    main_tex = paper_dir / "manuscript" / "main.tex"
    if not main_tex.exists():
        return set()
    raw = main_tex.read_text(encoding="utf-8", errors="ignore")
    m = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", raw, re.S)
    if not m:
        return set()
    found: set[str] = set()
    for tm in CLAIMS_TAG_RE.finditer(m.group(1)):
        for tok in re.split(r"[,;]", tm.group(1)):
            tok = tok.strip()
            if tok:
                found.add(tok)
    return found


def _load_events(paper_dir: Path) -> list[dict]:
    log_path = paper_dir / "docs" / "referee_events.jsonl"
    events: list[dict] = []
    if log_path.exists():
        for ln in log_path.read_text(encoding="utf-8", errors="ignore").splitlines():
            ln = ln.strip()
            if not ln:
                continue
            try:
                events.append(json.loads(ln))
            except ValueError:
                continue
    else:
        events = list(load_state(paper_dir).get("referee_history") or [])
    return events


def _valid_events(events: list[dict], cur_hash: str) -> list[dict]:
    out = []
    for ev in events:
        if not isinstance(ev, dict):
            continue
        if str(ev.get("status", "ok")).startswith("forced"):
            continue
        if ev.get("canary") == "miss":
            continue
        ph = ev.get("pack_hash") or ev.get("manuscript_hash")
        if ph and ph == cur_hash:
            out.append(ev)
    return out


def _human_signoffs(paper_dir: Path) -> set[str]:
    p = paper_dir / "docs" / "human_signoff.json"
    if not p.exists():
        return set()
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except ValueError:
        return set()
    if not isinstance(data, dict):
        return set()
    signed = data.get("signoffs") if isinstance(data.get("signoffs"), dict) else data.get("claims")
    return set(signed.keys()) if isinstance(signed, dict) else set()


def _detect_families(events: list[dict]) -> set[str]:
    fams: set[str] = set()
    try:
        from checklist import detect_model_families
    except Exception:
        detect_model_families = None  # type: ignore
    for ev in events:
        for f in ev.get("families") or []:
            fams.add(str(f))
        if detect_model_families and ev.get("models"):
            fams.update(detect_model_families(str(ev["models"])))
    return fams


def evaluate_assurance(paper_dir: Path) -> dict:
    cur_hash = manuscript_hash(paper_dir)
    st = load_state(paper_dir)
    events = _valid_events(_load_events(paper_dir), cur_hash)
    fams = _detect_families(events)
    has_blind = any("blind" in str(ev.get("role", "")).lower() for ev in events)
    has_review = bool(events)
    signed = _human_signoffs(paper_dir)
    findings = load_findings(paper_dir)
    py_checks = st.get("py_checks") or {}
    lean_axioms = st.get("lean_axioms") or {}

    proof_map = paper_dir / "docs" / "proof_map.md"
    rows, _errs, _has_hash = parse_ledger(proof_map.read_text(encoding="utf-8")) if proof_map.exists() else ([], [], False)
    contexts = extract_claim_contexts(paper_dir)
    abs_claims = _abstract_claims(paper_dir)

    # T1: Load exported per-claim fingerprint snapshot from latest round<N>/manifest.json or legacy manifest.json
    manifest_claims: dict[str, dict] = {}
    pack_base = paper_dir / "docs" / "referee_pack"
    manifest_cands: list[Path] = []
    if pack_base.exists():
        rdirs = []
        for p in pack_base.iterdir():
            if p.is_dir():
                m_rd = re.fullmatch(r"round(\d+)", p.name, re.I)
                if m_rd and (p / "manifest.json").exists():
                    rdirs.append((int(m_rd.group(1)), p / "manifest.json"))
        manifest_cands.extend(mp for _, mp in sorted(rdirs, key=lambda x: x[0], reverse=True))
    manifest_cands.append(pack_base / "manifest.json")
    manifest_path = next((p for p in manifest_cands if p.exists()), None)
    if manifest_path is not None:
        try:
            mdata = json.loads(manifest_path.read_text(encoding="utf-8"))
            if isinstance(mdata.get("claims"), dict):
                manifest_claims = mdata["claims"]
        except ValueError:
            manifest_claims = {}

    cur_fps: dict[str, str] = {}
    try:
        from claims_audit import claim_fingerprints

        cur_fps = claim_fingerprints(paper_dir)
    except Exception:
        cur_fps = {}

    # Build reverse dependency counts: how many claims reference `lbl`
    rev_deps: dict[str, int] = {}
    for lbl, info in contexts.items():
        for dep in info.get("deps") or []:
            rev_deps[dep] = rev_deps.get(dep, 0) + 1

    claims_out: list[dict] = []
    for row in rows:
        lbl = row.get("label", "").strip("`").strip()
        if not lbl:
            continue
        kind = row.get("kind", "").strip().lower()
        raw_status = row.get("status", "")
        if isinstance(raw_status, list):
            status_toks = {str(t).strip().lower() for t in raw_status if str(t).strip()}
        else:
            status_toks = {t.strip().lower() for t in str(raw_status).split(",") if t.strip()}
        raw_script = row.get("check_script") or row.get("script") or ""
        script = (raw_script[0] if isinstance(raw_script, list) and raw_script else str(raw_script)).strip("`").strip()
        raw_lean = row.get("lean_symbol") or row.get("lean") or ""
        lean_sym = (raw_lean[0] if isinstance(raw_lean, list) and raw_lean else str(raw_lean)).strip("`").strip()

        has_py_ok = bool(script and py_checks.get(script, {}).get("ok"))
        has_lean_clean = bool(
            lean_sym
            and any(lean_sym in k or k.endswith(lean_sym) for k in lean_axioms)
            and all("sorryAx" not in lean_axioms.get(k, []) for k in lean_axioms if lean_sym in k or k.endswith(lean_sym))
        )
        has_tool_or_lean = has_py_ok or has_lean_clean or ("lean-t2" in status_toks) or ("lean-t3" in status_toks)
        is_headline = lbl in abs_claims or kind in ("theorem", "corollary")

        # T1: Check per-claim fingerprint freshness vs. manifest.json snapshot
        exp_fp = (manifest_claims.get(lbl) or {}).get("fp")
        cur_fp = cur_fps.get(lbl)
        modified_after_review = bool(exp_fp and cur_fp and exp_fp != cur_fp)

        # Assurance level L0–L4
        if modified_after_review:
            level = "L0"
        elif not has_review:
            level = "L0"
        elif len(fams) >= 2 and has_blind:
            if has_tool_or_lean:
                level = "L4" if lbl in signed else "L3"
            else:
                level = "L2"
        else:
            level = "L1"

        # Risk score (R8)
        open_maj = sum(
            1
            for f in findings
            if f.get("claim") == lbl and f.get("severity") == "major" and f.get("status") == "open"
        )
        # T7: An open Major finding strictly caps assurance at L1 (never L2–L4).
        if open_maj and int(level[1]) > 1:
            level = "L1"
        risk = 0
        reasons: list[str] = []
        if modified_after_review:
            risk += 2
            reasons.append("modified-after-review")
        if not has_lean_clean and "lean-t2" not in status_toks and "lean-t3" not in status_toks:
            risk += 2
            reasons.append("no-lean")
        if is_headline:
            risk += 2
            reasons.append("headline")
        dep_cnt = rev_deps.get(lbl, 0)
        if dep_cnt:
            risk += min(3, dep_cnt)
            reasons.append(f"deps={dep_cnt}")
        if "sketch" in status_toks or "stated" in status_toks:
            risk += 1
            reasons.append("incomplete-status")
        if open_maj:
            risk += 3
            reasons.append(f"open-major={open_maj}")

        bucket = "high" if risk >= 5 else ("medium" if risk >= 3 else "low")
        claims_out.append({
            "label": lbl,
            "kind": kind,
            "headline": is_headline,
            "level": level,
            "risk_score": risk,
            "risk_bucket": bucket,
            "risk_reasons": reasons,
            "py_ok": has_py_ok,
            "lean_clean": has_lean_clean,
            "human_signed": lbl in signed,
            "open_major": open_maj,
        })

    shortlist = sorted(claims_out, key=lambda c: (-c["risk_score"], c["level"], c["label"]))[:10]
    return {
        "paper": paper_dir.name,
        "manuscript_hash": cur_hash,
        "valid_event_count": len(events),
        "families": sorted(fams),
        "has_valid_blind_event": has_blind,
        "claims": claims_out,
        "human_escalation_shortlist": shortlist,
    }


def render_markdown(rep: dict) -> str:
    lines = [
        f"# Claim Assurance & Residual Risk — `{rep['paper']}`",
        "",
        f"- **Manuscript hash:** `{rep['manuscript_hash']}`",
        f"- **Valid review events on current hash:** {rep['valid_event_count']} (families: `{', '.join(rep['families']) or 'none'}`, blind: `{rep['has_valid_blind_event']}`)",
        "",
        "## Per-Claim Assurance (L0–L4) & Risk",
        "",
        "| Claim | Kind | Headline | Level | Risk | Reasons | Tool/Lean | Signed |",
        "| :--- | :--- | :---: | :---: | :---: | :--- | :---: | :---: |",
    ]
    for c in rep["claims"]:
        tl = "Lean" if c["lean_clean"] else ("Py" if c["py_ok"] else "—")
        lines.append(
            f"| `{c['label']}` | {c['kind']} | {'yes' if c['headline'] else 'no'} "
            f"| **{c['level']}** | {c['risk_score']} ({c['risk_bucket']}) "
            f"| {', '.join(c['risk_reasons']) or '—'} | {tl} | {'yes' if c['human_signed'] else 'no'} |"
        )
    lines.extend(["", "## Human Escalation Shortlist (Top 10 Highest Risk)", ""])
    for i, c in enumerate(rep["human_escalation_shortlist"], 1):
        lines.append(f"{i}. `{c['label']}` — {c['level']}, risk={c['risk_score']} ({', '.join(c['risk_reasons']) or 'low'})")
    return "\n".join(lines) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description="Compute per-claim assurance L0–L4 and risk scores (R3 + R8).")
    ap.add_argument("--paper", required=True)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--check", action="store_true", help="Exit 1 if headline claims fall below minimum level")
    ap.add_argument("--submit", action="store_true", help="With --check, require headline >= L3 instead of L2")
    args = ap.parse_args()

    rep = evaluate_assurance(resolve_paper_dir(args.paper))
    if args.json:
        print(json.dumps(rep, indent=2, ensure_ascii=False))
    else:
        print(render_markdown(rep))

    if args.check:
        min_idx = 3 if args.submit else 2
        bad = [
            c
            for c in rep["claims"]
            if c["headline"] and int(c["level"][1]) < min_idx
        ]
        if bad:
            print(f"ASSURANCE CHECK FAILED ({len(bad)} headline claim(s) below L{min_idx}):")
            for c in bad:
                print(f"  - {c['label']}: {c['level']} (risk={c['risk_score']})")
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
