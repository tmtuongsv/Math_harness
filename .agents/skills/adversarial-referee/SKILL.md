---
name: adversarial-referee
description: >-
  Runs an independent, multi-perspective adversarial peer review of a paper
  draft using isolated subagents or run_workflow (proof rigor, counterexample
  hunting, and notation/citation audit). Use after completing a major proof or
  before finalizing a manuscript.
---

# Adversarial Peer Review

Evaluate the manuscript with strict journal-referee standards using isolated context so the reviewer does not inherit author confirmation bias.

## Execution

1. Run `run_workflow` (or three parallel `invoke_subagent` calls with `TypeName: "research"` or `"self"`) using the rubric in [references/referee_rubric.md](./references/referee_rubric.md):
   - **Referee A (Proof Rigor):** Audits `manuscript/` and `docs/proof_map.md` line-by-line for logical leaps, missing convergence conditions, and quantifier errors.
   - **Referee B (Assumptions & Counterexamples):** Attempts to break theorem claims using Python scripts in `code/python/` on edge-case distributions and checks for redundant assumptions.
   - **Referee C (Notation, Citations & Lean Sync):** Cross-checks `docs/notation.md`, `literature/references.bib` (`check_citations.py`, `verify_bib.py`), the attribution ledger in `docs/lit_matrix.md` (`attribution_audit.py`; spot-check quoted statements against the source PDFs), `lean_audit.py` status, and the claims ledger (`claims_audit.py`): every status in the ledger must be backed by evidence (script, Lean symbol, or source).
2. Aggregate all findings into `papers/<slug>/docs/referee_report.md` categorized as `Major`, `Minor`, or `Typo`.
3. Address every `Major` issue, re-run `build_latex.py`, `lean_audit.py`, and `claims_audit.py`, and re-verify before closing the review. Add `referee-reviewed` to a ledger row only for claims the referees actually examined in this round.
