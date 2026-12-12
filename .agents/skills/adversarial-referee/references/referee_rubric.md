# Journal Referee Rubric (Mathematics & Statistics)

Classify every finding as:
- **Major:** Logical gap, missing side condition (e.g. measurability/integrability/tightness/continuity/compactness/positivity), incorrect constant or bound direction, unjustified limit/integral/expectation swap, fabricated or mismatched citation, overclaimed contribution not backed by proofs, or Lean–LaTeX semantic mismatch (autoformalization drift / Tier 1–3 statement mismatch).
- **Minor:** Ambiguous notation, missing intuition/remark for boundary cases, weak examples, or overfull boxes / unclear cross-references.
- **Typo:** Spelling, punctuation, or minor LaTeX formatting issues.

## Required Sections in `docs/referee_report.md`

0. **Stamp Header (auto-inserted by `paper_state.py --stamp-referee`):** `<!-- manuscript-hash: ... -->`, `<!-- referee-stamped-at: ... -->`, `<!-- referee-models: ... -->`.
1. **Overall Verdict** (`Accept` / `Minor Revision` / `Major Revision` / `Reject`).
2. **Editor Assessment (Novelty & Positioning):** Direct comparison of the contribution statement against `docs/lit_matrix.md`; triviality check (could the main result be a direct corollary of known theorems via standard rescaling?); venue fit.
3. **Major Issues** (with exact file, line/equation, and concrete fix).
4. **Blind Proof Reconstruction Notes:** Which theorem(s)/lemma(s) were tested blind, where the blind prover got stuck or required extra hypotheses, and whether `04_proofs.tex` genuinely resolves those points.
5. **Minor Issues & Notation Discrepancies.**
6. **Verification Summary** (`check_citations.py`, `verify_bib.py`, `attribution_audit.py`, `claims_audit.py`, `build_latex.py`, `lean_audit.py --build`, Lean-to-English back-translation check, counterexample script results).
