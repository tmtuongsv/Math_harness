#!/usr/bin/env python3
"""Statement-level hashing for Lean 4 declarations (HARNESS v3, Task 4).

Computes a 12-hex SHA-256 hash of a Lean claim's statement signature together with all
definition declarations and global context lines (``variable``, ``universe``, ``open``,
``set_option``) in the paper's Lean module (and ``SharedProb``).

Properties:
  * Editing only the **proof body** (after ``:=`` or ``where`` at bracket depth 0) of a
    ``theorem``/``lemma`` does **not** change the hash.
  * Editing comments or whitespace does **not** change the hash.
  * Editing a theorem's type signature, any ``def``/``structure``/``class``/``abbrev``/
    ``instance``/``inductive``/``opaque``/``axiom`` in the module or ``SharedProb``, or any
    ``variable``/``universe``/``open``/``set_option`` line **does** change the hash.

Known limitations (by design):
  * Uses a column-0 regex/bracket heuristic rather than a full Lean 4 parser.
  * Custom macros, user-defined ``notation``, and definitions imported from files outside
    the paper's module and ``SharedProb`` may not be captured. When in doubt, the hash errs
    on the side of being coarser (including all module definitions) rather than silently
    missing a semantic change.

Import discipline:
  * This module intentionally does **not** import ``lean_audit`` or ``claims_audit`` at
    module level to avoid circular imports.
"""

from __future__ import annotations

import hashlib
import re
from pathlib import Path

from paper_state import DEFAULT_LEAN_ROOT, lean_files

THEOREM_KINDS = ("theorem", "lemma", "example")
DEF_KINDS = ("def", "structure", "class", "abbrev", "instance", "inductive", "opaque", "axiom")
ALL_KINDS = THEOREM_KINDS + DEF_KINDS
CTX_KEYWORDS = ("variable", "universe", "open", "set_option")

MODIFIERS = r"(?:@\[[^\]]*\]\s+|(?:private|protected|noncomputable|partial|unsafe|scoped|local)\s+)*"
DECL_START_RE = re.compile(
    r"^" + MODIFIERS + r"(?P<kind>" + "|".join(ALL_KINDS) + r")\b(?:\s+(?P<name>[A-Za-z_][A-Za-z0-9_'.]*))?"
)
CTX_START_RE = re.compile(r"^(?:" + "|".join(CTX_KEYWORDS) + r")\b")
NS_START_RE = re.compile(r"^namespace\s+([A-Za-z_][A-Za-z0-9_.]*)\b")
SECTION_START_RE = re.compile(r"^section(?:\s+([A-Za-z_][A-Za-z0-9_.]*))?\b")
END_RE = re.compile(r"^end(?:\s+([A-Za-z_][A-Za-z0-9_.]*))?\b")
STOP_COL0_RE = re.compile(r"^(?:namespace|section|end|import|#|mutual\b|attribute\b)")


def strip_lean_comments(text: str) -> str:
    """Remove Lean ``--`` line comments and nested ``/- ... -/`` / ``/-- ... -/`` block comments.

    Newlines inside block comments are preserved so column-0 declaration heuristics stay accurate.
    String literals are preserved as-is so ``--`` or ``/-`` inside strings are not stripped.
    """
    out: list[str] = []
    i, n = 0, len(text)
    block_depth = 0
    in_string = False
    while i < n:
        ch = text[i]
        if in_string:
            out.append(ch)
            if ch == "\\" and i + 1 < n:
                out.append(text[i + 1])
                i += 2
                continue
            if ch == '"':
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
            elif ch == "\n":
                out.append("\n")
                i += 1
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
        if ch == '"':
            in_string = True
            out.append(ch)
            i += 1
            continue
        out.append(ch)
        i += 1
    return "".join(out)


def _norm_ws(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def extract_theorem_signature(decl_text: str) -> str:
    """Return the theorem/lemma header up to the first ``:=`` or ``where`` at bracket depth 0."""
    depth = 0
    in_string = False
    i, n = 0, len(decl_text)
    openers = {"(", "[", "{", "⟨"}
    closers = {")", "]", "}", "⟩"}
    while i < n:
        ch = decl_text[i]
        if in_string:
            if ch == "\\" and i + 1 < n:
                i += 2
                continue
            if ch == '"':
                in_string = False
            i += 1
            continue
        if ch == '"':
            in_string = True
            i += 1
            continue
        if ch in openers:
            depth += 1
            i += 1
            continue
        if ch in closers:
            depth = max(0, depth - 1)
            i += 1
            continue
        if depth == 0:
            if decl_text[i : i + 2] == ":=":
                return _norm_ws(decl_text[:i])
            if decl_text[i : i + 5] == "where":
                before_ok = i == 0 or not (decl_text[i - 1].isalnum() or decl_text[i - 1] == "_")
                after_ok = i + 5 == n or not (decl_text[i + 5].isalnum() or decl_text[i + 5] == "_")
                if before_ok and after_ok:
                    return _norm_ws(decl_text[:i])
        i += 1
    return _norm_ws(decl_text)


def _is_col0_boundary(line: str) -> bool:
    if not line or line[0].isspace():
        return False
    return bool(
        DECL_START_RE.match(line)
        or CTX_START_RE.match(line)
        or STOP_COL0_RE.match(line)
    )


def parse_lean_file(path: Path) -> dict:
    """Parse column-0 declarations and global context lines from a single Lean file."""
    clean = strip_lean_comments(path.read_text(encoding="utf-8", errors="ignore"))
    lines = clean.splitlines()
    ns_stack: list[tuple[str, str | None]] = []  # ("ns"|"sec", name)
    theorems: list[dict] = []
    definitions: list[dict] = []
    context_lines: list[str] = []

    i, n = 0, len(lines)
    while i < n:
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        if line[0].isspace():
            i += 1
            continue

        m_ns = NS_START_RE.match(line)
        if m_ns:
            ns_stack.append(("ns", m_ns.group(1)))
            i += 1
            continue
        m_sec = SECTION_START_RE.match(line)
        if m_sec:
            ns_stack.append(("sec", m_sec.group(1)))
            i += 1
            continue
        m_end = END_RE.match(line)
        if m_end:
            target = m_end.group(1)
            if target:
                for idx in range(len(ns_stack) - 1, -1, -1):
                    if ns_stack[idx][1] == target:
                        del ns_stack[idx:]
                        break
            elif ns_stack:
                ns_stack.pop()
            i += 1
            continue

        if CTX_START_RE.match(line):
            buf = [line]
            j = i + 1
            while j < n and not _is_col0_boundary(lines[j]):
                if lines[j].strip():
                    buf.append(lines[j])
                j += 1
            context_lines.append(_norm_ws("\n".join(buf)))
            i = j
            continue

        m_decl = DECL_START_RE.match(line)
        if m_decl:
            kind = m_decl.group("kind")
            raw_name = m_decl.group("name") or ""
            buf = [line]
            j = i + 1
            while j < n and not _is_col0_boundary(lines[j]):
                buf.append(lines[j])
                j += 1
            block = "\n".join(buf).strip()
            ns_prefix = ".".join(name for tag, name in ns_stack if tag == "ns" and name)
            full_name = f"{ns_prefix}.{raw_name}" if (ns_prefix and raw_name) else raw_name
            short_name = raw_name.split(".")[-1] if raw_name else ""
            if kind in THEOREM_KINDS:
                theorems.append(
                    {
                        "kind": kind,
                        "name": full_name,
                        "short_name": short_name,
                        "signature": extract_theorem_signature(block),
                        "file": str(path),
                    }
                )
            else:
                definitions.append(
                    {
                        "kind": kind,
                        "name": full_name,
                        "short_name": short_name,
                        "body": _norm_ws(block),
                        "file": str(path),
                    }
                )
            i = j
            continue

        i += 1

    return {
        "theorems": theorems,
        "definitions": definitions,
        "context_lines": context_lines,
    }


def inspect_lean_statements(
    module: str,
    symbols: list[str],
    lean_root: Path = DEFAULT_LEAN_ROOT,
) -> dict:
    """Compute statement hash and extracted Lean signatures/definitions for ``symbols``.

    Returns a dict with keys: ``hash`` (12-hex str or None), ``errors`` (list[str]),
    ``matched`` (list[dict]), ``definitions`` (list[dict]), ``context_lines`` (list[str]).
    """
    files = lean_files(module, lean_root)
    errors: list[str] = []
    if not files:
        return {
            "hash": None,
            "errors": [f"No Lean files found for module '{module}' under {lean_root}"],
            "matched": [],
            "definitions": [],
            "context_lines": [],
        }

    all_decls: list[dict] = []
    all_defs: list[dict] = []
    all_ctx: list[str] = []
    for f in files:
        parsed = parse_lean_file(f)
        all_decls.extend(parsed["theorems"])
        all_defs.extend(parsed["definitions"])
        all_ctx.extend(parsed["context_lines"])

    # Symbols may refer to either theorems/lemmas or definitions (e.g. a def/axiom).
    searchable = all_decls + [
        {
            "kind": d["kind"],
            "name": d["name"],
            "short_name": d["short_name"],
            "signature": d["body"],
            "file": d["file"],
        }
        for d in all_defs
    ]

    matched: list[dict] = []
    for sym in symbols:
        sym_clean = sym.strip().strip("`")
        if not sym_clean:
            continue
        exact = [d for d in searchable if d["name"] == sym_clean]
        if len(exact) == 1:
            matched.append(exact[0])
            continue
        if len(exact) > 1:
            errors.append(
                f"Lean symbol '{sym_clean}' is ambiguous ({len(exact)} exact declarations match); disambiguate in module '{module}'"
            )
            continue
        tail = sym_clean.split(".")[-1]
        by_short = [d for d in searchable if d["short_name"] == tail]
        if len(by_short) == 1:
            matched.append(by_short[0])
        elif len(by_short) == 0:
            errors.append(
                f"Lean symbol '{sym_clean}' not found in module '{module}' (under {lean_root})"
            )
        else:
            names = ", ".join(sorted({d["name"] or d["short_name"] for d in by_short}))
            errors.append(
                f"Lean symbol '{sym_clean}' is ambiguous ({len(by_short)} declarations share short name '{tail}': {names})"
            )

    if errors or not matched:
        if not matched and not errors:
            errors.append("No Lean symbols provided for lean_statement_hash")
        return {
            "hash": None,
            "errors": errors,
            "matched": matched,
            "definitions": all_defs,
            "context_lines": all_ctx,
        }

    sig_parts = sorted(f"{m['name']}::{m['signature']}" for m in matched)
    def_hash = hashlib.sha256("\n".join(d["body"] for d in all_defs).encode("utf-8")).hexdigest()
    ctx_blob = "\n".join(all_ctx)
    h = hashlib.sha256(
        ("\n".join(sig_parts) + "\n--DEFS--\n" + def_hash + "\n--CTX--\n" + ctx_blob).encode("utf-8")
    ).hexdigest()[:12]
    return {
        "hash": h,
        "errors": [],
        "matched": matched,
        "definitions": all_defs,
        "context_lines": all_ctx,
    }


def lean_statement_hash(
    module: str,
    symbols: list[str],
    lean_root: Path = DEFAULT_LEAN_ROOT,
) -> tuple[str | None, list[str]]:
    """Return ``(12-hex hash or None, errors)`` for the given module and symbol list."""
    res = inspect_lean_statements(module, symbols, lean_root=lean_root)
    return res["hash"], res["errors"]
