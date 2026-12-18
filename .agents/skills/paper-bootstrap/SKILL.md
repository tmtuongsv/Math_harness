---
name: paper-bootstrap
description: >-
  Initializes a new isolated paper workspace under papers/ and creates its
  corresponding Lean 4 module inside the shared ~/lean_workspace/. Use when
  starting a new probability or statistics research paper.
---

# Paper Bootstrap

Create a self-contained paper workspace synchronized with the shared `Mathlib` workspace.

## Steps

1. Confirm with the user (or extract from request):
   - Lowercase hyphenated `slug` (e.g., `martingale-concentration`).
   - Sequence prefix `xx_` starting from `00` (auto-incremented `00`, `01`, `02`, ... based on existing directories in `papers/`), forming `xx_<year>-<slug>` (e.g., `00_2026-martingale-concentration`).
   - Working `title`.
   - LaTeX `documentclass` (`amsart` default, or `article`).
   - Target default Lean verification tier (`1`, `2`, or `3`; default `1`).
2. Run the bootstrap script from the repository root (either from scratch or promoted from an approved Step 0 idea in `ideas/<year>-<slug>/`):
   ```bash
   # From scratch:
   ~/.venv/bin/python shared/scripts/new_paper.py \
     --slug "<slug>" \
     --title "<title>" \
     --journal amsart \
     --lean-tier 1

   # Or promoted from a Step 0 idea blueprint:
   ~/.venv/bin/python shared/scripts/new_paper.py \
     --from-idea "<year>-<slug>" \
     --journal amsart \
     --lean-tier 1
   ```
3. Inspect the generated `papers/<year>-<slug>/AGENTS.md` and `docs/notation.md`, and customize standing assumptions and target journal notes.
4. Verify the starter manuscript compiles cleanly:
   ```bash
   ~/.venv/bin/python shared/scripts/build_latex.py --paper "<year>-<slug>"
   ```
5. Verify the starter Lean module compiles inside `~/lean_workspace/`:
   ```bash
   ~/.venv/bin/python shared/scripts/lean_audit.py --paper "<year>-<slug>" --build
   ```
