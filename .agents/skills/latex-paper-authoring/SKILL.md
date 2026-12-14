---
name: latex-paper-authoring
description: >-
  Writes publication-grade English mathematics manuscripts in LaTeX, including
  introduction/contribution craft, notation consistency, pre-submission
  checklists, publication-quality figures, and clean pdflatex + bibtex builds.
  Use when drafting or editing sections, figures, or preparing submissions.
---

# LaTeX Manuscript Authoring

Draft clear, concise, journal-ready pure probability papers in English.

## Steps

1. Read `papers/<slug>/docs/notation.md`, `docs/proof_map.md`, and `docs/lit_matrix.md` before writing or editing sections.
2. **Writing the Introduction & Contribution Statement (`01_intro.tex`):**
   - Open with the precise mathematical problem and why classical results fail or remain incomplete (ground every comparison in `docs/lit_matrix.md`).
   - Include a crisp **Main contributions** list (3–5 bullets) where every bullet states a concrete mathematical advance and cross-references the exact `\ref{thm:...}` / `\ref{lem:...}` / `\ref{prop:...}`.
   - Never claim a stronger bound, weaker assumption, or wider scope in the abstract/introduction than what is actually proved in `03_main_results.tex` and verified in `docs/proof_map.md`.
   - Keep a `% claims: thm:..., lem:...` comment inside `\begin{abstract}` listing every result announced there.
3. Keep section files modular under `manuscript/sections/` and reference figures placed in `manuscript/figures/` using relative paths (`figures/...`).
4. Ensure every `\cite{...}` key exists in `papers/<slug>/literature/references.bib` and every `\ref{...}` / `\eqref{...}` matches an explicit `\label{...}`.
   - Every new `\label{thm:|lem:|prop:|cor:|conj:|claim:...}` needs a claims-ledger row in `docs/proof_map.md` (`claims_audit.py`).
   - Every theorem-level citation needs an attribution-ledger row in `docs/lit_matrix.md` (`attribution_audit.py`).
5. Check custom macros and notation consistency against `docs/notation.md`:
   ```bash
   ~/.venv/bin/python shared/scripts/notation_audit.py --paper "<slug>"
   ```
6. If generating plots with R (`Rscript`) or Python (`~/.venv/bin/python`), save PDFs directly to `manuscript/figures/`, always center plot titles and subtitles (e.g., `theme(plot.title = element_text(hjust = 0.5), plot.subtitle = element_text(hjust = 0.5))` in `ggplot2`, or centered titles in `matplotlib`), and verify they render cleanly.
7. Compile and inspect logs via:
   ```bash
   ~/.venv/bin/python shared/scripts/build_latex.py --paper "<slug>"
   ```
8. Verify zero LaTeX errors, zero undefined citations/references, and minimal/zero overfull `\hbox` warnings before concluding.

## Pre-Submission Checklist

Before copying a manuscript to `/mnt/data/publicPapers/` for journal or arXiv submission, verify every item:

- **Metadata:** Accurate author name(s), affiliation(s), email/ORCID, **MSC 2020** primary and secondary codes (`\subjclass[2020]{...}`), and **Keywords** (`\keywords{...}`).
- **AI-assistance disclosure:** Include a concise, honest disclosure statement aligned with the target journal's policy (e.g., specifying Lean 4 formalization, symbolic/numerical checking, or editorial drafting assistance).
- **Reproducibility:** Record exact versions of Lean 4, Mathlib commit/tag, Python, and R packages; ensure every constant and figure can be regenerated from the reproducibility package.
- **Context markers:** Standing assumptions written as prose (not inside an `assumption`/`definition` environment) must be wrapped in `% ctx:start` ... `% ctx:end` so the claims ledger's `Context hash` notices when they change.
- **Hypotheses & human signoff (v3):** Populate `docs/hypotheses.md` (non-vacuity Table A + ablation Table B) for all abstract/`lean-t3` claims, and ensure the user has signed every `R_lean` claim via `signoff.py` before claiming "formally verified" / "machine-checked" / "Lean" in the abstract.
- **Full audit gate (automated by `release_gate.py --paper <slug>`):** All of `build_latex.py`, `lean_audit.py --build`, `claims_audit.py --strict` (including `hypotheses.md` and `human_signoff.json`), `attribution_audit.py`, `verify_bib.py`, and `notation_audit.py` pass cleanly, and `docs/referee_report.md` is stamped with the final manuscript hash (`paper_state.py --status`).
