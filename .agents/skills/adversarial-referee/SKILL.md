---
name: adversarial-referee
description: >-
  Runs an independent, multi-perspective adversarial peer review of a paper
  draft using isolated subagents or run_workflow (proof rigor, counterexample
  hunting, notation/citation/Lean sync, Editor novelty check, and blind proof
  reconstruction), then stamps docs/referee_report.md with the manuscript hash.
  Use after completing a major proof or before finalizing a manuscript.
---

# Adversarial Peer Review

Evaluate the manuscript with strict journal-referee standards using isolated context so reviewers do not inherit author confirmation bias.

## Execution

1. **Multi-model & isolated dispatch:** Run `run_workflow` (or parallel `invoke_subagent` calls with `TypeName: "research"` or `"self"`) using the rubric in [references/referee_rubric.md](./references/referee_rubric.md). Whenever multiple models are available, assign at least one distinct model (e.g. `Model: "pro"` vs `"inherit"`/`"flash"`, or another model family) to reduce correlated blind spots, and record the exact model mapping for the report stamp.
   - **Referee A (Proof Rigor):** Audits `manuscript/`, `docs/proof_map.md`, and `docs/hypotheses.md` line-by-line for logical leaps, missing convergence/measurability/integrability conditions, quantifier errors, and flags any hypothesis lacking a counterexample (Table B) or any main claim lacking a non-vacuity witness (Table A).
   - **Referee B (Assumptions & Counterexamples):** Attempts to break theorem claims using Python scripts in `code/python/` (adversarial optimization / edge-case distributions) and checks for redundant assumptions.
   - **Referee C (Notation, Citations & Lean Sync):** Cross-checks `docs/notation.md`, `literature/references.bib` (`check_citations.py`, `verify_bib.py`), the attribution ledger in `docs/lit_matrix.md` (`attribution_audit.py`; spot-check quoted statements against source PDFs), `lean_audit.py` status, and the claims ledger (`claims_audit.py`): every status must be backed by evidence (script, Lean symbol, or source) and matching `Statement hash`. For every `lean-t*` claim, performs or audits an **independent blind Lean-to-English back-translation** (reading only the `.lean` definitions/signatures, then comparing against `.tex`) to catch autoformalization drift, and verifies that core inequalities/quantitative lemmas target Tier 2 (or document a Mathlib gap).
   - **Editor (Novelty, Significance & Positioning):** Reads `manuscript/main.tex` (abstract), `01_intro.tex` (contribution statement), `03_main_results.tex`, and `docs/lit_matrix.md`. Evaluates whether the main results are genuinely non-trivial relative to the closest prior work, flags any overclaiming between abstract/intro and proved theorems, and assesses venue fit. (Note: an AI Editor complements but never replaces a human domain expert's judgment on novelty.)
2. **Blind Proof Reconstruction (Main Theorems & Critical Lemmas):** For the headline theorem(s) and any non-Lean-formalized core lemma, spawn an isolated subagent given **only** the definitions (`02_setup.tex`) and theorem statement(s) (**without** `04_proofs.tex`). Ask it to attempt a proof or identify where a hidden hypothesis or nontrivial step is required. Compare its sticking points against `04_proofs.tex` to expose hand-waved steps.
3. Aggregate all findings into `papers/<slug>/docs/referee_report.md` categorized as `Major`, `Minor`, or `Typo`, including the **Editor Assessment** and **Blind Reconstruction Notes** sections.
4. Address every `Major` issue, re-run `build_latex.py`, `lean_audit.py --build`, `claims_audit.py`, `attribution_audit.py`, and `verify_bib.py --offline`.
5. **Stamp the report** so staleness is machine-detectable. The stamp refuses a report without non-empty `Overall Verdict` (Accept / Minor Revision / Major Revision / Reject), `Editor Assessment`, `Major Issues` and `Blind Proof Reconstruction` headings, or with TODO/TBD placeholders. It stores the current manuscript hash and a per-claim fingerprint snapshot (statement, context, proof and dependencies):
   ```bash
   ~/.venv/bin/python shared/scripts/paper_state.py --paper "<slug>" --stamp-referee --models "A=<model>,B=<model>,C=<model>,Editor=<model>,Blind=<model>"
   ```
   Add `referee-reviewed` to a claims-ledger row in `docs/proof_map.md` only for claims actually examined in this round. If a claim (or its context, proof or a lemma it depends on) is edited later, `claims_audit.py` flags that claim's review as `stale`; `paper_state.py --status` shows how many claims changed since the stamp.

## Cross-Model / External Refereeing (`referee_pack.py`)

When you want an external model family (e.g., Claude, GPT, o3, DeepSeek in another UI or CLI) to review the draft without sharing context with the authoring agent:

1. **Export self-contained packs** (line-numbered manuscript + ledgers + verification status in `01_full_review_pack.md`, and a proof-stripped `02_blind_reconstruction_pack.md` + PDF if built):
   ```bash
   ~/.venv/bin/python shared/scripts/referee_pack.py --paper "<slug>" --export [--include-lean]
   ```
2. Send `01_full_review_pack.md` to one or more external models and `02_blind_reconstruction_pack.md` to an isolated session; save their Markdown replies.
3. **Import and validate** the external report(s) into `docs/referee_report.md` (checks `manuscript_hash` consistency and required rubric headings):
   ```bash
   ~/.venv/bin/python shared/scripts/referee_pack.py --paper "<slug>" --import --review <full_review.md> --blind <blind_notes.md>
   ```
4. Address all `Major` issues (`M1, M2, ...`), re-run the full audit suite, and stamp `docs/referee_report.md` with the exact external model names (`--models "A=...,Blind=..."`).
