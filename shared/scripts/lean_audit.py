#!/usr/bin/env python3
"""Audit Lean 4 verification status (Tier 1/2/3) in ~/lean_workspace.

Checks performed:
  1. Source scan (always): counts `sorry`, `admit`, `native_decide`,
     user-declared `axiom`s, `unsafe`/`implemented_by`/`extern`, and `debug.skipKernelTC` escapes.
  2. Build (``--build``): runs ``lake build <module>``.
  3. Axiom audit (``--build`` or ``--axioms``): runs ``lake env lean`` on every module file
     containing ``#print axioms`` and parses the reported axioms. Only
     ``propext``, ``Classical.choice`` and ``Quot.sound`` are allowed; ``sorryAx`` is allowed
     only below Tier 3. ``Lean.ofReduceBool`` / ``Lean.trustCompiler`` (from ``native_decide``)
     and any custom axiom are always rejected.

On a successful ``--build`` the script clears ``needs_lean_build`` in ``.agents/.last_check.json``
(so the Stop hook stops blocking) and records the audit verdict.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import subprocess
from pathlib import Path

from check_citations import REPO_ROOT, resolve_paper_dir
from paper_state import lean_module as paper_lean_module, paper_dirs, record_lean


DEFAULT_LEAN_ROOT = Path.home() / "lean_workspace"
LAST_CHECK_PATH = REPO_ROOT / ".agents" / ".last_check.json"

STANDARD_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
ALWAYS_FORBIDDEN_AXIOMS = {"Lean.ofReduceBool", "Lean.trustCompiler"}

# token name -> (regex, forbidden at every tier?)
SOURCE_PATTERNS: dict[str, tuple[re.Pattern[str], bool]] = {
    "sorry": (re.compile(r"\bsorry\b"), False),
    "admit": (re.compile(r"\badmit\b"), False),
    "native_decide": (re.compile(r"\bnative_decide\b"), True),
    "axiom_decl": (re.compile(r"^\s*(?:@\[[^\]]*\]\s*)?(?:private\s+|protected\s+|noncomputable\s+)*axiom\s", re.M), True),
    "unsafe": (re.compile(r"^\s*(?:@\[[^\]]*\]\s*)?(?:private\s+|protected\s+)*unsafe\s", re.M), True),
    "implemented_by": (re.compile(r"@\[\s*(?:[^\]]*,\s*)?(?:implemented_by|extern)\b"), True),
    "debug_skip_kernel": (re.compile(r"debug\.skipKernelTC|set_option\s+debug\.skip"), True),
}

AXIOMS_RE = re.compile(r"'([^']+)'\s+depends on axioms:\s*\[([^\]]*)\]", re.S)
NO_AXIOMS_RE = re.compile(r"'([^']+)'\s+does not depend on any axioms")


def strip_lean_comments(text: str) -> str:
    out: list[str] = []
    i = 0
    n = len(text)
    block_depth = 0
    in_string = False
    while i < n:
        if in_string:
            if text[i] == "\\" and i + 1 < n:
                i += 2
                continue
            if text[i] == '"':
                in_string = False
            i += 1
            continue
        if block_depth > 0:
            if text[i : i + 2] == "/-":
                block_depth += 1
                i += 2
            elif text[i : i + 2] == "-/":
                block_depth -= 1
                i += 2
            else:
                i += 1
            continue
        if text[i : i + 2] == "--":
            while i < n and text[i] != "\n":
                i += 1
            continue
        if text[i : i + 2] == "/-":
            block_depth += 1
            i += 2
            continue
        if text[i] == '"':
            in_string = True
            out.append(" ")
            i += 1
            continue
        out.append(text[i])
        i += 1
    return "".join(out)


def infer_module_from_paper(paper_dir: Path) -> str | None:
    agents_md = paper_dir / "AGENTS.md"
    if not agents_md.exists():
        return None
    text = agents_md.read_text(encoding="utf-8")
    m = re.search(r"Papers\.[A-Za-z0-9_]+", text)
    return m.group(0) if m else None


def infer_tier_from_paper(paper_dir: Path) -> int | None:
    for name in ("docs/proof_map.md", "AGENTS.md"):
        p = paper_dir / name
        if p.exists():
            m = re.search(r"paper tier:\s*\**\s*Tier\s*([123])", p.read_text(encoding="utf-8"), re.I)
            if m:
                return int(m.group(1))
    return None


def lean_env() -> dict[str, str]:
    env = os.environ.copy()
    elan_bin = str(Path.home() / ".elan" / "bin")
    if elan_bin not in env.get("PATH", ""):
        env["PATH"] = f"{elan_bin}:{env.get('PATH', '')}"
    return env


def scan_sources(files: list[Path], lean_root: Path) -> tuple[dict[str, dict[str, int]], dict[str, int]]:
    per_file: dict[str, dict[str, int]] = {}
    totals = {k: 0 for k in SOURCE_PATTERNS}
    totals["print_axioms"] = 0
    for f in files:
        clean = strip_lean_comments(f.read_text(encoding="utf-8"))
        counts = {k: len(rx.findall(clean)) for k, (rx, _) in SOURCE_PATTERNS.items()}
        counts["print_axioms"] = len(re.findall(r"#print\s+axioms\b", clean))
        for k, v in counts.items():
            totals[k] += v
        per_file[str(f.relative_to(lean_root))] = counts
    return per_file, totals


def run_axiom_audit(files: list[Path], lean_root: Path) -> tuple[dict[str, list[str]], list[str]]:
    """Return ({decl: [axioms]}, errors) by elaborating every file containing #print axioms."""
    results: dict[str, list[str]] = {}
    errors: list[str] = []
    env = lean_env()
    for f in files:
        if not re.search(r"#print\s+axioms\b", strip_lean_comments(f.read_text(encoding="utf-8"))):
            continue
        proc = subprocess.run(
            ["lake", "env", "lean", str(f)],
            cwd=str(lean_root),
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )
        out = proc.stdout + "\n" + proc.stderr
        if proc.returncode != 0:
            errors.append(f"`lake env lean {f.relative_to(lean_root)}` failed (exit {proc.returncode}): {out.strip()[:400]}")
        for m in AXIOMS_RE.finditer(out):
            results[m.group(1)] = [a.strip() for a in m.group(2).replace("\n", " ").split(",") if a.strip()]
        for m in NO_AXIOMS_RE.finditer(out):
            results[m.group(1)] = []
    return results, errors


def check_ledger_lean_claims(paper_dir: Path | None, axioms: dict[str, list[str]] | None) -> list[str]:
    """Verify per-claim lean-t2 / lean-t3 ledger entries exist in `#print axioms` and have no sorryAx."""
    if paper_dir is None or axioms is None:
        return []
    pm = paper_dir / "docs" / "proof_map.md"
    if not pm.exists():
        return []
    text = pm.read_text(encoding="utf-8")
    m = re.search(r"<!--\s*claims-ledger:start\s*-->(.*?)<!--\s*claims-ledger:end\s*-->", text, re.S)
    if not m:
        return []
    problems: list[str] = []
    for line in m.group(1).splitlines():
        s = line.strip()
        if not s.startswith("|") or s.startswith("| :---") or s.startswith("| Label"):
            continue
        cells = [c.strip().strip("`") for c in s.strip("|").split("|")]
        if len(cells) < 6:
            continue
        lbl = cells[0]
        # Handle both 7-col and 8-col ledgers (with/without Statement hash)
        if len(cells) >= 8:
            status_cell, lean_sym = cells[3], cells[5]
        else:
            status_cell, lean_sym = cells[2], cells[4]
        tokens = {t.strip() for t in status_cell.split(",") if t.strip()}
        if not ({"lean-t2", "lean-t3"} & tokens):
            continue
        if not lean_sym or lean_sym in {"-", "—", "none", "N/A"}:
            problems.append(f"claim `{lbl}` has lean-t2/lean-t3 status but no Lean symbol in proof_map.md")
            continue
        matched = [
            decl for decl in axioms
            if decl == lean_sym or decl.endswith("." + lean_sym)
        ]
        if not matched:
            problems.append(
                f"claim `{lbl}` ({'/'.join(sorted({'lean-t2', 'lean-t3'} & tokens))}) names Lean symbol "
                f"`{lean_sym}`, which was not found in `#print axioms` output"
            )
            continue
        for decl in matched:
            bad = [a for a in axioms[decl] if a not in STANDARD_AXIOMS]
            if bad:
                problems.append(
                    f"claim `{lbl}` symbol `{decl}` depends on forbidden axioms at lean-t2/t3: {', '.join(bad)}"
                )
    return problems


def judge(tier: int, totals: dict[str, int], axioms: dict[str, list[str]] | None) -> list[str]:
    problems: list[str] = []
    for key, (_, always) in SOURCE_PATTERNS.items():
        n = totals.get(key, 0)
        if n and (always or tier >= 3):
            problems.append(f"source contains {n} occurrence(s) of `{key}` (forbidden at Tier {tier})")
    if axioms is not None:
        for decl, axs in sorted(axioms.items()):
            bad = []
            for a in axs:
                if a in STANDARD_AXIOMS:
                    continue
                if a == "sorryAx" and tier < 3:
                    continue
                bad.append(a)
            if bad:
                problems.append(f"`{decl}` depends on non-standard axioms: {', '.join(bad)}")
        if tier >= 3 and not axioms:
            problems.append("Tier 3 claimed but no `#print axioms` output was found; add an AxiomAudit.lean file")
    return problems


def update_last_check(module: str, build_ok: bool, problems: list[str]) -> None:
    if not LAST_CHECK_PATH.parent.exists():
        return
    data: dict = {}
    if LAST_CHECK_PATH.exists():
        try:
            data = json.loads(LAST_CHECK_PATH.read_text(encoding="utf-8"))
        except Exception:
            data = {}
    if build_ok:
        data["needs_lean_build"] = False
    data["last_lean_module"] = module
    data["last_lean_build_ok"] = build_ok
    data["last_lean_audit_problems"] = problems
    data["last_lean_audit_at"] = dt.datetime.now(dt.timezone.utc).isoformat()
    LAST_CHECK_PATH.write_text(json.dumps(data, indent=2), encoding="utf-8", newline="\n")


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit Lean 4 trust surface (sorry/axioms) and optionally build.")
    parser.add_argument("--paper", help="Paper slug or directory path")
    parser.add_argument("--module", help="Lean module name (e.g., Papers.Y2026SmokeTest)")
    parser.add_argument("--lean-root", default=str(DEFAULT_LEAN_ROOT), help="Path to shared lean_workspace")
    parser.add_argument("--tier", type=int, choices=[1, 2, 3], help="Target tier (default: read from proof_map.md, else 1)")
    parser.add_argument("--build", action="store_true", help="Run `lake build <module>` then the axiom audit")
    parser.add_argument("--axioms", action="store_true", help="Run the axiom audit without a full `lake build`")
    parser.add_argument("--json", action="store_true", help="Print a JSON report")
    args = parser.parse_args()

    module = args.module
    paper_dir: Path | None = None
    if args.paper:
        paper_dir = resolve_paper_dir(args.paper)
        module = module or infer_module_from_paper(paper_dir)
    elif module:
        for cand in paper_dirs():
            if paper_lean_module(cand) == module:
                paper_dir = cand
                break
    if not module:
        raise SystemExit("Provide --module Papers.<Name> or --paper <slug> containing Papers.<Name> in AGENTS.md.")
    tier = args.tier or (infer_tier_from_paper(paper_dir) if paper_dir else None) or 1

    lean_root = Path(args.lean_root).expanduser().resolve()
    rel_parts = module.split(".")
    mod_dir = lean_root.joinpath(*rel_parts)
    barrel = lean_root.joinpath(*rel_parts[:-1], f"{rel_parts[-1]}.lean")

    files: list[Path] = []
    if barrel.exists():
        files.append(barrel)
    if mod_dir.exists():
        files.extend(sorted(mod_dir.rglob("*.lean")))
    if not files:
        raise SystemExit(f"No Lean files found for module '{module}' under {lean_root}")

    per_file, totals = scan_sources(files, lean_root)

    build_ok: bool | None = None
    if args.build:
        proc = subprocess.run(["lake", "build", module], cwd=str(lean_root), env=lean_env(), check=False)
        build_ok = proc.returncode == 0

    axioms: dict[str, list[str]] | None = None
    axiom_errors: list[str] = []
    if (args.build and build_ok) or args.axioms:
        axioms, axiom_errors = run_axiom_audit(files, lean_root)

    problems = axiom_errors + judge(tier, totals, axioms) + check_ledger_lean_claims(paper_dir, axioms)
    if build_ok is False:
        problems.insert(0, f"`lake build {module}` failed")

    if args.build:
        update_last_check(module, bool(build_ok), problems)
        if paper_dir is not None:
            record_lean(paper_dir, bool(build_ok) and not problems, problems, lean_root)

    report = {
        "module": module,
        "lean_root": str(lean_root),
        "tier": tier,
        "files": per_file,
        "totals": totals,
        "build_ok": build_ok,
        "axioms": axioms,
        "problems": problems,
        "ok": not problems,
    }
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"Lean module: {module} (root: {lean_root}) | target Tier {tier}")
        for name, c in per_file.items():
            flags = ", ".join(f"{k}={v}" for k, v in c.items() if v)
            print(f"  - {name}: {flags or 'clean'}")
        print("Totals: " + ", ".join(f"{k}={v}" for k, v in totals.items()))
        if axioms is not None:
            print(f"Axiom audit: {len(axioms)} declaration(s) inspected")
            for decl, axs in sorted(axioms.items()):
                print(f"  * {decl}: [{', '.join(axs)}]")
        for p in problems:
            print(f"PROBLEM: {p}")
        print("Lean audit PASSED." if not problems else "Lean audit FAILED.")
    return 0 if not problems else 1


if __name__ == "__main__":
    raise SystemExit(main())
