#!/usr/bin/env python3
"""Check LaTeX citations against references.bib and validate begin/end balance."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[2]

CITE_RE = re.compile(
    r"\\(?:cite|citep|citet|citealp|citealt|parencite|textcite|nocite)\*?(?:\[[^\]]*\])*\s*\{([^}]*)\}"
)
BIB_ENTRY_RE = re.compile(r"@([a-zA-Z]+)\s*\{\s*([^,\s]+)\s*,")
ENV_RE = re.compile(r"\\(begin|end)\{([^}]+)\}")


def strip_tex_comments(text: str) -> str:
    lines = []
    for line in text.splitlines():
        out = []
        i = 0
        while i < len(line):
            ch = line[i]
            if ch == "\\" and i + 1 < len(line):
                out.append(line[i : i + 2])
                i += 2
                continue
            if ch == "%":
                break
            out.append(ch)
            i += 1
        lines.append("".join(out))
    return "\n".join(lines)


def parse_bib(bib_path: Path) -> tuple[dict[str, dict[str, str]], list[str]]:
    errors: list[str] = []
    entries: dict[str, dict[str, str]] = {}
    if not bib_path.exists():
        return entries, [f"Missing bibliography file: {bib_path}"]

    text = bib_path.read_text(encoding="utf-8")
    matches = list(BIB_ENTRY_RE.finditer(text))
    for idx, m in enumerate(matches):
        entry_type = m.group(1).lower()
        key = m.group(2).strip()
        if entry_type in {"comment", "preamble", "string"}:
            continue
        start = m.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
        body = text[start:end]
        if key in entries:
            errors.append(f"Duplicate BibTeX key: {key}")
        fields = {
            fm.group(1).lower(): fm.group(2).strip()
            for fm in re.finditer(r"([a-zA-Z]+)\s*=\s*(?:\{([^}]*)\}|\"([^\"]*)\"|(\d+))", body)
        }
        entries[key] = {"_type": entry_type, **fields}
        if not (re.search(r"\b(author|editor)\s*=", body, re.I) and re.search(r"\btitle\s*=", body, re.I) and re.search(r"\byear\s*=", body, re.I)):
            errors.append(f"BibTeX entry '{key}' missing author/editor, title, or year")
    return entries, errors


def check_tex_file(tex_path: Path) -> tuple[set[str], list[str]]:
    raw = tex_path.read_text(encoding="utf-8")
    clean = strip_tex_comments(raw)
    cited: set[str] = set()
    for m in CITE_RE.finditer(clean):
        for k in m.group(1).split(","):
            k = k.strip()
            if k:
                cited.add(k)

    env_errors: list[str] = []
    stack: list[tuple[str, int]] = []
    for line_no, line in enumerate(clean.splitlines(), start=1):
        for em in ENV_RE.finditer(line):
            kind, env = em.group(1), em.group(2).strip()
            if kind == "begin":
                stack.append((env, line_no))
            else:
                if not stack:
                    env_errors.append(f"{tex_path.name}:{line_no}: unexpected \\end{{{env}}}")
                elif stack[-1][0] != env:
                    open_env, open_line = stack.pop()
                    env_errors.append(
                        f"{tex_path.name}:{line_no}: expected \\end{{{open_env}}} (opened L{open_line}), found \\end{{{env}}}"
                    )
                else:
                    stack.pop()
    for env, line_no in stack:
        env_errors.append(f"{tex_path.name}:{line_no}: unclosed \\begin{{{env}}}")

    return cited, env_errors


def resolve_paper_dir(paper_arg: str) -> Path:
    p = Path(paper_arg)
    if p.exists():
        return p.resolve()
    candidate = REPO_ROOT / "papers" / paper_arg
    if candidate.exists():
        return candidate.resolve()
    matches = sorted((REPO_ROOT / "papers").glob(f"*{paper_arg}*"))
    if len(matches) == 1:
        return matches[0].resolve()
    raise SystemExit(f"Cannot resolve paper directory for '{paper_arg}'")


def audit_paper(paper_dir: Path) -> dict:
    manuscript_dir = paper_dir / "manuscript"
    bib_path = paper_dir / "literature" / "references.bib"
    tex_files = sorted(manuscript_dir.rglob("*.tex")) if manuscript_dir.exists() else []

    entries, bib_errors = parse_bib(bib_path)
    all_cited: set[str] = set()
    env_errors: list[str] = []
    for tf in tex_files:
        cited, errs = check_tex_file(tf)
        all_cited.update(cited)
        env_errors.extend(errs)

    missing_keys = sorted(k for k in all_cited if k not in entries)
    citation_errors = [f"Missing BibTeX entry for \\cite{{{k}}}" for k in missing_keys]

    return {
        "paper": str(paper_dir),
        "tex_files": len(tex_files),
        "bib_entries": len(entries),
        "cited_keys": sorted(all_cited),
        "missing_citations": missing_keys,
        "citation_errors": citation_errors,
        "bib_errors": bib_errors,
        "env_errors": env_errors,
        "ok": not (citation_errors or bib_errors or env_errors),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Check citations and LaTeX environment balance.")
    parser.add_argument("--paper", required=True, help="Paper slug or directory path")
    parser.add_argument("--json", action="store_true", help="Output JSON report")
    args = parser.parse_args()

    paper_dir = resolve_paper_dir(args.paper)
    result = audit_paper(paper_dir)

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"Paper: {result['paper']}")
        print(f"TeX files: {result['tex_files']} | Bib entries: {result['bib_entries']} | Cited keys: {len(result['cited_keys'])}")
        for err in result["bib_errors"] + result["citation_errors"] + result["env_errors"]:
            print(f"ERROR: {err}")
        if result["ok"]:
            print("Citation and environment check PASSED.")

    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
