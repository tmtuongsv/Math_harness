#!/usr/bin/env python3
"""Two-tier paper lifecycle checklist (machine-verified Tier 1 + human-owned Tier 2).

Prevents skipped steps across sessions by computing Tier 1 status live from disk and
`.harness_state.json` (never self-ticked) and combining it with human-owned milestones
in `papers/<slug>/docs/checklist.md`.

Usage:
    checklist.py --paper <slug>          # print full 2-tier checklist + NEXT STEP
    checklist.py --paper <slug> --init   # create docs/checklist.md if missing
    checklist.py --paper <slug> --sync   # refresh Tier 1 snapshot in docs/checklist.md
    checklist.py --all                   # compact dashboard for every paper in papers/
    checklist.py --paper <slug> --json   # JSON report
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
from pathlib import Path

from check_citations import audit_paper, resolve_paper_dir
from paper_state import (
    REPO_ROOT,
    freshness,
    load_state,
    manuscript_hash,
    now,
    paper_dirs,
    referee_report_problems,
)

TEMPLATE_PATH = REPO_ROOT / "shared" / "templates" / "paper_template" / "docs" / "checklist.md"
AUTO_START = "<!-- checklist-auto:start -->"
AUTO_END = "<!-- checklist-auto:end -->"
HUMAN_START = "<!-- checklist-human:start -->"
HUMAN_END = "<!-- checklist-human:end -->"

AI_RE = re.compile(r"artificial intelligence|\bAI\b|language model|\bLLM", re.I)
HUMAN_BOX_RE = re.compile(r"^\s*-\s*\[([ xX])\]\s*\*\*(H\d+)\s*[—–-]\s*([^*]+?):\*\*\s*(.*)$")

FAMILY_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("claude", re.compile(r"\b(?:claude|anthropic|sonnet|opus|haiku)\b", re.I)),
    ("openai", re.compile(r"\b(?:gpt(?:[- ]?\d[\w.]*)?|chatgpt|openai|o[134](?:-mini|-pro)?)\b", re.I)),
    ("gemini", re.compile(r"\b(?:gemini|google|neon|flash(?:_lite)?)\b|(?:(?<=A=)|(?<=B=)|(?<=C=)|(?<=Editor=)|(?<=Blind=))pro\b", re.I)),
    ("deepseek", re.compile(r"\bdeepseek\b", re.I)),
    ("qwen", re.compile(r"\bqwen\b", re.I)),
    ("llama", re.compile(r"\bllama\b", re.I)),
    ("mistral", re.compile(r"\bmistral\b", re.I)),
    ("grok", re.compile(r"\bgrok\b", re.I)),
)


def detect_model_families(text: str) -> list[str]:
    """Extract canonical independent model family names from a model string or report header."""
    found: list[str] = []
    for fam, pat in FAMILY_PATTERNS:
        if pat.search(text):
            found.append(fam)
    return sorted(set(found))


def extract_referee_rigor(paper_dir: Path) -> dict:
    """Inspect docs/referee_report.md, docs/referee_pack/, and .harness_state.json referee_history."""
    st = load_state(paper_dir)
    rep = paper_dir / "docs" / "referee_report.md"
    rep_text = rep.read_text(encoding="utf-8", errors="ignore") if rep.exists() else ""

    families: set[str] = set()
    # 1. Header metadata comments in docs/referee_report.md (ignore placeholders like <YOUR_MODEL_NAME>)
    for m in re.finditer(r"<!--\s*(?:referee-models?|blind-model):\s*(.+?)\s*-->", rep_text, re.I):
        val = m.group(1).strip()
        if "YOUR_MODEL_NAME" not in val and "<" not in val:
            families.update(detect_model_families(val))

    # 2. Recorded history in .harness_state.json (skip forced imports or canary misses)
    history: list[dict] = list(st.get("referee_history") or [])
    for ev in history:
        if isinstance(ev, dict):
            if str(ev.get("status", "ok")).startswith("forced") or ev.get("canary") == "miss":
                continue
            if ev.get("models"):
                families.update(detect_model_families(str(ev["models"])))
            for f in ev.get("families") or []:
                families.add(str(f))

    # 3. External review files archived under docs/referee_pack/ (including round1/ etc.)
    pack_dir = paper_dir / "docs" / "referee_pack"
    external_files = 0
    if pack_dir.exists():
        pack_names = {
            "01_full_review_pack.md",
            "02_blind_reconstruction_pack.md",
            "02_blind_tier0_pack.md",
            "03_lean_backtranslation_pack.md",
        }
        for p in sorted(pack_dir.rglob("*.md")):
            if p.name in pack_names:
                continue
            txt = p.read_text(encoding="utf-8", errors="ignore")
            hdrs = [
                h.strip()
                for h in re.findall(r"<!--\s*(?:referee-model|blind-model):\s*(.+?)\s*-->", txt, re.I)
                if "YOUR_MODEL_NAME" not in h and "<" not in h
            ]
            if hdrs:
                external_files += 1
                for h in hdrs:
                    families.update(detect_model_families(h))

    # Determine latest verdict from history or report text
    verdict: str | None = None
    if history:
        for ev in reversed(history):
            if ev.get("verdict"):
                verdict = str(ev["verdict"])
                break
    if verdict is None and rep_text:
        m_v = re.search(r"(?:Post-Revision\s+Verdict|Overall\s+Verdict)\s*:?\s*\**\s*(Accept|Minor\s+Revision|Major\s+Revision|Reject)", rep_text, re.I)
        if m_v:
            verdict = m_v.group(1).strip()

    rubric_ok = bool(rep_text) and not referee_report_problems(rep_text)
    sorted_fams = sorted(families)
    external_rounds = sum(1 for ev in history if ev.get("kind") == "external_import")
    stamp_rounds = sum(1 for ev in history if ev.get("kind") == "stamp")

    return {
        "report_exists": rep.exists(),
        "rubric_ok": rubric_ok,
        "families": sorted_fams,
        "family_count": len(sorted_fams),
        "external_files_found": external_files,
        "external_imports_recorded": external_rounds,
        "stamps_recorded": stamp_rounds,
        "latest_verdict": verdict,
    }


def git_dirty_files(paper_dir: Path) -> list[str] | None:
    """Return list of git-dirty paths inside paper_dir, or None if git is unavailable."""
    try:
        rel = paper_dir.relative_to(REPO_ROOT).as_posix()
    except ValueError:
        return None
    try:
        res = subprocess.run(
            ["git", "status", "--porcelain", rel],
            cwd=str(REPO_ROOT),
            capture_output=True,
            text=True,
            timeout=5,
        )
    except Exception:
        return None
    if res.returncode != 0:
        return None
    return [line.strip() for line in res.stdout.splitlines() if line.strip()]


def parse_human_checklist(paper_dir: Path) -> list[dict]:
    """Parse Tier 2 human checkboxes from docs/checklist.md."""
    p = paper_dir / "docs" / "checklist.md"
    if not p.exists():
        return []
    text = p.read_text(encoding="utf-8", errors="ignore")
    s_idx = text.find(HUMAN_START)
    e_idx = text.find(HUMAN_END)
    block = text[s_idx + len(HUMAN_START):e_idx] if (s_idx != -1 and e_idx != -1 and e_idx > s_idx) else text
    items: list[dict] = []
    for line in block.splitlines():
        m = HUMAN_BOX_RE.match(line)
        if m:
            items.append({
                "id": m.group(2),
                "title": m.group(3).strip(),
                "done": m.group(1).lower() == "x",
                "detail": m.group(4).strip(),
            })
    return items


def _paper_title(paper_dir: Path) -> str:
    main_tex = paper_dir / "manuscript" / "main.tex"
    if main_tex.exists():
        txt = main_tex.read_text(encoding="utf-8", errors="ignore")
        m = re.search(r"\\title(?:\[[^\]]*\])?\{([^}]+)\}", txt)
        if m:
            return re.sub(r"\s+", " ", m.group(1)).strip()
    return paper_dir.name


def init_checklist(paper_dir: Path) -> Path:
    dest = paper_dir / "docs" / "checklist.md"
    if dest.exists():
        return dest
    dest.parent.mkdir(parents=True, exist_ok=True)
    if TEMPLATE_PATH.exists():
        content = TEMPLATE_PATH.read_text(encoding="utf-8")
        content = (
            content.replace("{{PAPER_TITLE}}", _paper_title(paper_dir))
            .replace("{{PAPER_SLUG}}", paper_dir.name)
            .replace("{{TITLE}}", _paper_title(paper_dir))
            .replace("{{SLUG}}", paper_dir.name)
        )
    else:
        content = (
            f"# Paper Lifecycle Checklist — {paper_dir.name}\n\n"
            f"## Tier 1 — Machine-Verified Status (Auto-Generated)\n\n"
            f"{AUTO_START}\n{AUTO_END}\n\n"
            f"## Tier 2 — Human Author & Submission Milestones\n\n"
            f"{HUMAN_START}\n"
            f"- [ ] **H1 — Author read-through:** Author personally read `manuscript/main.pdf` and verified every proof.\n"
            f"- [ ] **H2 — Target venue & formatting:** Target journal/venue chosen.\n"
            f"- [ ] **H3 — Public release staged:** Exported via `release_gate.py --export`.\n"
            f"- [ ] **H4 — arXiv preprint:** Posted preprint on arXiv.\n"
            f"- [ ] **H5 — Journal submission:** Submitted manuscript to journal.\n"
            f"- [ ] **H6 — Journal referee revisions:** Completed post-submission revisions or N/A.\n"
            f"{HUMAN_END}\n"
        )
    dest.write_text(content, encoding="utf-8", newline="\n")
    return dest


def evaluate_checklist(paper_dir: Path) -> dict:
    """Compute live Tier 1 machine-verified items, Tier 2 human items, and NEXT STEP."""
    from attribution_audit import audit_attributions
    from claims_audit import audit_claims, expand_inputs, parse_ledger
    from notation_audit import audit_notation
    from verify_bib import offline_problems

    st = load_state(paper_dir)
    fr = freshness(paper_dir)
    cit = audit_paper(paper_dir)
    claims = audit_claims(paper_dir, strict=True)
    att = audit_attributions(paper_dir)
    bib_probs = offline_problems(paper_dir)
    notation = audit_notation(paper_dir)
    rigor = extract_referee_rigor(paper_dir)
    dirty = git_dirty_files(paper_dir)

    tier1: list[dict] = []

    # T1. LaTeX build
    pdf_exists = (paper_dir / "manuscript" / "main.pdf").exists()
    lsum = st.get("latex_summary") or {}
    overfull = lsum.get("overfull_hbox")
    cit_errs = cit["bib_errors"] + cit["citation_errors"] + cit["env_errors"]
    if fr["latex_fresh"] and pdf_exists and not cit_errs:
        detail = f"fresh PDF (overfull hbox: {overfull})" if overfull is not None else "fresh PDF, 0 errors"
        tier1.append({"id": "T1", "name": "LaTeX build & citations", "status": "DONE", "detail": detail})
    else:
        why = []
        if not fr["latex_fresh"]:
            why.append("stale/missing build")
        if not pdf_exists:
            why.append("no main.pdf")
        if cit_errs:
            why.append(f"{len(cit_errs)} citation/env error(s)")
        tier1.append({
            "id": "T1",
            "name": "LaTeX build & citations",
            "status": "FAIL",
            "detail": "; ".join(why),
            "action": f"Run `build_latex.py --paper {paper_dir.name}`",
        })

    # T2. Bibliography & Attribution
    if not bib_probs and not att["errors"]:
        tier1.append({
            "id": "T2",
            "name": "Bibliography & attribution",
            "status": "DONE",
            "detail": f"bib verified; {att.get('ledger_rows', 0)} attribution row(s) clean",
        })
    else:
        tier1.append({
            "id": "T2",
            "name": "Bibliography & attribution",
            "status": "FAIL",
            "detail": f"{len(bib_probs)} bib problem(s), {len(att['errors'])} attribution error(s)",
            "action": f"Run `verify_bib.py --paper {paper_dir.name}` and `attribution_audit.py --paper {paper_dir.name}`",
        })

    # T3. Python numerical checks
    py_checks = st.get("py_checks") or {}
    proof_map = paper_dir / "docs" / "proof_map.md"
    parsed_ledger = parse_ledger(proof_map.read_text(encoding="utf-8", errors="ignore"))[0] if proof_map.exists() else []
    ledger_scripts = sorted({
        s.strip("` ")
        for r in parsed_ledger
        for s in (r.get("scripts") or [])
        if s.strip("` ") not in ("—", "-", "none", "N/A", "")
    })
    py_fail = [k for k, v in py_checks.items() if not v.get("ok")]
    py_missing = [s for s in ledger_scripts if s not in py_checks]
    if not ledger_scripts and not py_checks:
        tier1.append({"id": "T3", "name": "Python verification scripts", "status": "N/A", "detail": "no check scripts in ledger"})
    elif not py_fail and not py_missing:
        tier1.append({
            "id": "T3",
            "name": "Python verification scripts",
            "status": "DONE",
            "detail": f"{len(py_checks)} script(s) PASS",
        })
    else:
        tier1.append({
            "id": "T3",
            "name": "Python verification scripts",
            "status": "FAIL",
            "detail": f"failed={len(py_fail)}, unrecorded={len(py_missing)}",
            "action": f"Run `run_py_check.py --paper {paper_dir.name} --script <script>`",
        })

    # T4. Lean 4 audit
    if fr["lean_hash"] is None:
        tier1.append({"id": "T4", "name": "Lean 4 build & axioms", "status": "N/A", "detail": "no Lean module"})
    elif fr["lean_fresh"] and not fr["lean_problems"]:
        ax_cnt = len(st.get("lean_axioms") or {})
        tier1.append({
            "id": "T4",
            "name": "Lean 4 build & axioms",
            "status": "DONE",
            "detail": f"{fr['lean_module']} fresh ({ax_cnt} decls axiom-clean)",
        })
    else:
        tier1.append({
            "id": "T4",
            "name": "Lean 4 build & axioms",
            "status": "FAIL",
            "detail": f"fresh={fr['lean_fresh']}, problems={len(fr['lean_problems'])}",
            "action": f"Run `lean_audit.py --paper {paper_dir.name} --build`",
        })

    # T5. Human Lean signoffs (R_lean)
    so = claims.get("signoffs") or {"valid": 0, "required": 0}
    if so["required"] == 0:
        tier1.append({"id": "T5", "name": "Human Lean signoffs", "status": "N/A", "detail": "0/0 required"})
    elif so["valid"] >= so["required"]:
        tier1.append({"id": "T5", "name": "Human Lean signoffs", "status": "DONE", "detail": f"{so['valid']}/{so['required']} signed"})
    else:
        tier1.append({
            "id": "T5",
            "name": "Human Lean signoffs",
            "status": "FAIL",
            "detail": f"{so['valid']}/{so['required']} signed",
            "action": f"Human must run `signoff.py --paper {paper_dir.name}` in an interactive terminal",
        })

    # T6. Claims ledger & hypotheses.md (strict)
    if not claims["errors"]:
        tier1.append({
            "id": "T6",
            "name": "Claims ledger & hypotheses (strict)",
            "status": "DONE",
            "detail": f"{len(claims.get('tex_claim_labels', []))} claim(s) synced & strict-clean",
        })
    else:
        tier1.append({
            "id": "T6",
            "name": "Claims ledger & hypotheses (strict)",
            "status": "FAIL",
            "detail": f"{len(claims['errors'])} strict error(s): {claims['errors'][0]}",
            "action": f"Run `claims_audit.py --paper {paper_dir.name} --strict` and resolve errors",
        })

    # T7. Notation & Pre-submission metadata
    main_tex = paper_dir / "manuscript" / "main.tex"
    tex_all = expand_inputs(main_tex) if main_tex.exists() else ""
    meta_missing = []
    if not re.search(r"\\subjclass", tex_all):
        meta_missing.append("\\subjclass")
    if not re.search(r"\\keywords", tex_all):
        meta_missing.append("\\keywords")
    if not AI_RE.search(tex_all):
        meta_missing.append("AI disclosure")
    not_errs = notation.get("errors", [])
    if not not_errs and not meta_missing:
        tier1.append({"id": "T7", "name": "Notation & metadata", "status": "DONE", "detail": "notation clean; MSC/keywords/AI disclosure present"})
    else:
        tier1.append({
            "id": "T7",
            "name": "Notation & metadata",
            "status": "FAIL",
            "detail": f"notation_errors={len(not_errs)}, missing={', '.join(meta_missing) or 'none'}",
            "action": "Fix notation_audit errors and add missing MSC/keywords/AI disclosure",
        })

    # T8. Referee report stamp (freshness)
    if fr["referee_fresh"] and rigor["rubric_ok"]:
        tier1.append({
            "id": "T8",
            "name": "Referee report stamp",
            "status": "DONE",
            "detail": f"fresh for hash {fr['manuscript_hash']}",
        })
    else:
        changed = fr.get("referee_claims_changed")
        st_txt = "missing" if fr["referee_hash"] is None else (f"stale ({changed} claims changed)" if changed is not None else "stale")
        tier1.append({
            "id": "T8",
            "name": "Referee report stamp",
            "status": "FAIL",
            "detail": st_txt,
            "action": f"Complete adversarial referee round and stamp with `paper_state.py --paper {paper_dir.name} --stamp-referee --models \"...\"`",
        })

    # T9. Multi-family external referee rigor (>= 2 distinct model families)
    fams = rigor["families"]
    if rigor["family_count"] >= 2 and fr["referee_fresh"]:
        tier1.append({
            "id": "T9",
            "name": "Multi-family referee rigor",
            "status": "DONE",
            "detail": f"{rigor['family_count']} model families ({', '.join(fams)}); external files={rigor['external_files_found']}",
        })
    elif rigor["family_count"] == 1:
        tier1.append({
            "id": "T9",
            "name": "Multi-family referee rigor",
            "status": "WARN",
            "detail": f"only 1 model family ({fams[0]}) recorded — recommend >= 2 independent families",
            "action": f"Export external pack (`referee_pack.py --paper {paper_dir.name} --export`) and review on a 2nd independent model family",
        })
    else:
        tier1.append({
            "id": "T9",
            "name": "Multi-family referee rigor",
            "status": "WARN",
            "detail": f"families={fams or 'none'}, referee_fresh={fr['referee_fresh']}",
            "action": f"Run cross-model external review (`referee_pack.py --paper {paper_dir.name} --export`) and record `--models` when stamping",
        })

    # T10. Git commit hygiene
    if dirty is None:
        tier1.append({"id": "T10", "name": "Git milestone committed", "status": "N/A", "detail": "git unavailable"})
    elif not dirty:
        tier1.append({"id": "T10", "name": "Git milestone committed", "status": "DONE", "detail": f"clean working tree for papers/{paper_dir.name}"})
    else:
        tier1.append({
            "id": "T10",
            "name": "Git milestone committed",
            "status": "WARN",
            "detail": f"{len(dirty)} uncommitted path(s) in papers/{paper_dir.name}",
            "action": f"Review and commit `papers/{paper_dir.name}/` locally",
        })

    # Tier 2: Human checkboxes
    checklist_path = paper_dir / "docs" / "checklist.md"
    human_items = parse_human_checklist(paper_dir)

    # Determine single canonical NEXT STEP
    next_step = "All machine & human milestones complete!"
    first_fail = next((t for t in tier1 if t["status"] == "FAIL"), None)
    first_warn = next((t for t in tier1 if t["status"] == "WARN"), None)
    first_human = next((h for h in human_items if not h["done"]), None)
    if first_fail:
        next_step = f"[{first_fail['id']}] {first_fail.get('action') or first_fail['detail']}"
    elif first_warn:
        next_step = f"[{first_warn['id']}] {first_warn.get('action') or first_warn['detail']}"
    elif not checklist_path.exists():
        next_step = f"Initialize human checklist: `checklist.py --paper {paper_dir.name} --init --sync`"
    elif first_human:
        next_step = f"[{first_human['id']}] Human step: {first_human['title']}"

    t1_applicable = [t for t in tier1 if t["status"] != "N/A"]
    t1_done = sum(1 for t in t1_applicable if t["status"] == "DONE")
    h_done = sum(1 for h in human_items if h["done"])

    return {
        "paper": paper_dir.name,
        "manuscript_hash": fr["manuscript_hash"],
        "checked_at": now(),
        "tier1": tier1,
        "tier1_done": t1_done,
        "tier1_total": len(t1_applicable),
        "referee_rigor": rigor,
        "checklist_exists": checklist_path.exists(),
        "tier2": human_items,
        "tier2_done": h_done,
        "tier2_total": len(human_items),
        "next_step": next_step,
    }


def render_tier1_markdown(report: dict) -> str:
    lines = [
        f"_Last synced: `{report['checked_at']}` | Manuscript hash: `{report['manuscript_hash']}` | Tier 1: `{report['tier1_done']}/{report['tier1_total']}`_",
        "",
        "| ID | Check | Status | Details |",
        "| :--- | :--- | :---: | :--- |",
    ]
    icon = {"DONE": "DONE", "WARN": "WARN", "FAIL": "FAIL", "N/A": "N/A"}
    for t in report["tier1"]:
        lines.append(f"| `{t['id']}` | {t['name']} | **{icon[t['status']]}** | {t['detail']} |")
    lines.extend(["", f"**Next step:** {report['next_step']}"])
    return "\n".join(lines)


def sync_checklist_file(paper_dir: Path, report: dict) -> Path:
    dest = init_checklist(paper_dir)
    text = dest.read_text(encoding="utf-8")
    auto_md = render_tier1_markdown(report)
    new_block = f"{AUTO_START}\n{auto_md}\n{AUTO_END}"
    if AUTO_START in text and AUTO_END in text:
        pattern = re.compile(re.escape(AUTO_START) + r".*?" + re.escape(AUTO_END), re.S)
        text = pattern.sub(lambda _: new_block, text, count=1)
    else:
        text = text.rstrip() + "\n\n## Tier 1 — Machine-Verified Status (Auto-Generated)\n\n" + new_block + "\n"
    dest.write_text(text, encoding="utf-8", newline="\n")
    return dest


def print_report(report: dict) -> None:
    print(f"=== Lifecycle Checklist: {report['paper']} (hash={report['manuscript_hash']}) ===")
    print(f"Tier 1 — Machine-verified ({report['tier1_done']}/{report['tier1_total']}):")
    for t in report["tier1"]:
        print(f"  [{t['status']:4s}] {t['id']:3s} {t['name']:36s} — {t['detail']}")
    print(f"Tier 2 — Human milestones ({report['tier2_done']}/{report['tier2_total']}):")
    if not report["checklist_exists"]:
        print(f"  (docs/checklist.md not initialized; run `checklist.py --paper {report['paper']} --init --sync`)")
    else:
        for h in report["tier2"]:
            box = "x" if h["done"] else " "
            print(f"  [{box}]    {h['id']:3s} {h['title']}")
    print(f"NEXT STEP: {report['next_step']}")


def main() -> int:
    ap = argparse.ArgumentParser(description="Two-tier paper lifecycle checklist.")
    ap.add_argument("--paper", help="Paper slug or directory path")
    ap.add_argument("--all", action="store_true", help="Compact dashboard across all papers")
    ap.add_argument("--init", action="store_true", help="Initialize docs/checklist.md if missing")
    ap.add_argument("--sync", action="store_true", help="Sync Tier 1 snapshot into docs/checklist.md")
    ap.add_argument("--json", action="store_true", help="Emit JSON output")
    args = ap.parse_args()

    if args.all or not args.paper:
        dirs = paper_dirs()
        reports = [evaluate_checklist(d) for d in dirs]
        if args.json:
            print(json.dumps(reports, indent=2))
            return 0
        for r in reports:
            fams = ",".join(r["referee_rigor"]["families"]) or "none"
            h_str = f"{r['tier2_done']}/{r['tier2_total']}" if r["checklist_exists"] else "uninit"
            print(
                f"{r['paper']:34s} T1={r['tier1_done']}/{r['tier1_total']} "
                f"fams=[{fams}] H={h_str:6s} | NEXT: {r['next_step']}"
            )
        return 0

    paper_dir = resolve_paper_dir(args.paper)
    if args.init:
        init_checklist(paper_dir)
    report = evaluate_checklist(paper_dir)
    if args.sync:
        sync_checklist_file(paper_dir, report)
        # Re-evaluate so checklist_exists / tier2 reflect newly initialized file
        report = evaluate_checklist(paper_dir)

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print_report(report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
