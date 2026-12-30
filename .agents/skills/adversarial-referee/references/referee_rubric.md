# Journal Referee Rubric (Mathematics & Statistics)

Classify every finding as:
- **Major:** Logical gap, missing side condition (e.g. measurability/integrability/tightness/continuity/compactness/positivity; or for inequalities/PDEs: domain regularity, function-space density at critical exponents, unjustified vanishing of boundary/singularity terms in integration by parts, or unproved sharpness/attainability claims), incorrect constant or bound direction, unjustified limit/integral/expectation swap, fabricated or mismatched citation, overclaimed contribution not backed by proofs, or Lean–LaTeX semantic mismatch (autoformalization drift, coercion `ℕ → ℝ`, junk values like `x / 0 = 0`, hidden typeclass binders, filter semantics `∀ᶠ`).
- **Minor:** Ambiguous notation, missing intuition/remark for boundary cases, weak examples, or overfull boxes / unclear cross-references.
- **Typo:** Spelling, punctuation, or minor LaTeX formatting issues.

## Consistency Rule

- Verdict **`Accept`** or **`Minor Revision`** is forbidden while any `major` finding in `docs/referee_findings.json` remains `open`.

## Required Sections in `docs/referee_report.md`

0. **Stamp Header (auto-inserted by `paper_state.py --stamp-referee`):** `<!-- manuscript-hash: ... -->`, `<!-- referee-stamped-at: ... -->`, `<!-- referee-models: ... -->`, `<!-- referee-claims: ... -->`.
1. **Overall Verdict** (`Accept` / `Minor Revision` / `Major Revision` / `Reject`).
2. **Editor Assessment (Novelty & Positioning):** Direct comparison of the contribution statement against `docs/lit_matrix.md` **plus independent literature search queries** and any omitted prior work; triviality check; venue fit. (Human confirmation recorded in `docs/novelty_signoff.json` for `--level submit`.)
3. **Major Issues & Disposition Ledger:** Each `M*` with exact file, line/equation, concrete fix, and status synced with `docs/referee_findings.json` (`open` / `fixed` / `rebutted` / `deferred`).
4. **Blind Proof Reconstruction Notes (Tier 0 vs. Tier 1):** Separate Tier 0 and Tier 1 summaries, where the blind prover got stuck or required extra hypotheses, which lemmas emerged as the core creative steps, whether `04_proofs.tex` genuinely resolves those points, and **Canary outcome** (`hit` / `miss` / `none`, `canary_id`, mutation type — without leaking the canary position into blind packs).
5. **Lean Back-Translation Comparison (if applicable):** Structured 6-field output from the isolated Lean-only subagent compared against `.tex` by Referee C.
6. **Minor Issues & Notation Discrepancies.**
7. **Verification Summary & Residual Risk (`L0–L4`):** Output summary of `check_citations.py`, `verify_bib.py`, `attribution_audit.py`, `claims_audit.py`, `build_latex.py`, `lean_audit.py --build`, `referee_findings.py --audit`, `referee_assurance.py` (residual-risk table + top-10 Human Escalation Shortlist), and Referee B counterexample search domain + minimum safety margin.
