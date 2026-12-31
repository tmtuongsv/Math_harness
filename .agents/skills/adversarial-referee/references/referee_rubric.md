# Journal Referee Rubric (Mathematics & Statistics — Iron-Tight v3.2)

## Iron-Tight Operating Principles (Internal & External Rounds)

- **Zero-Sycophancy Charter ("Guilty Until Proven Innocent"):** Default prior is **Reject**; zero flattery, zero diplomatic softening. Never pass `"standard"`, `"straightforward"`, `"easily seen"`, `"similarly"`, `"by density"`, or `"integration by parts"` without verifying the underlying convergence/regularity/boundary theorem. Never downgrade a missing hypothesis or unproved step to `"Future work"`.
- **Evidence-Locked Harshness & Quantifier Self-Check:** Every Major issue or Kill-Shot MUST cite `(file:line / label, concrete failure mechanism, minimal fix)`. Before declaring any claim `BROKEN`, write out the exact quantifier order (`∀` vs. `∃`) and verify on a concrete instance that the alleged counterexample satisfies EVERY hypothesis. Tag external prior-art citations `[Verified DOI/arXiv/URL]` or `[From Memory — Needs API Check]`.
- **Active Falsification:** Test at least 1–2 extreme regimes (degenerate/atomic/heavy-tailed/lattice for probability; `N = 1, 2`, `k ≡ 0`, critical exponents, cutoffs, signed vs. nonnegative weights for inequalities/PDEs) and hand-verify at least one explicit constant or critical IBP/limit swap.
- **Anti-Skimming Coverage & Lean Fidelity:** Audit 100% of labelled claims in a `Claim-by-Claim Audit Table` (`VERIFIED` / `GAP` / `BROKEN` / `UNVERIFIED` — honestly mark uninspected claims `UNVERIFIED`) and check that prose does not overclaim Lean scope (Tier 2 auxiliary core vs. Tier 3 full formalization).
- **Round 2+ Anti-Band-Aid Audit:** On Round `N >= 2`, explicitly check whether Round `N - 1` patches added artificial hypotheses, silently weakened headline theorems, or introduced contradictions elsewhere.
- **Mandatory Standalone `.md` Deliverable (Internal & External):** Every review (internal subagent or external model) MUST be archived as a standalone `.md` file in `docs/referee_raw/round<N>/` stamped with `<!-- referee-round: N -->`, `<!-- referee-pack-hash: <hash> -->`, and the exact real model ID (never `inherit`).

## Severity Classification

Classify every finding as:
- **Major:** Logical gap, missing side condition (e.g. measurability/integrability/tightness/continuity/compactness/positivity; or for inequalities/PDEs: domain regularity, function-space density at critical exponents, unjustified vanishing of boundary/singularity terms in integration by parts, or unproved sharpness/attainability claims), incorrect constant or bound direction, unjustified limit/integral/expectation swap, fabricated or mismatched citation, overclaimed contribution not backed by proofs, or Lean–LaTeX semantic mismatch (autoformalization drift, coercion `ℕ → ℝ`, junk values like `x / 0 = 0`, hidden typeclass binders, filter semantics `∀ᶠ`).
- **Minor:** Ambiguous notation, missing intuition/remark for boundary cases, weak examples, or overfull boxes / unclear cross-references.
- **Typo:** Spelling, punctuation, or minor LaTeX formatting issues.

## Consistency Rule

- Verdict **`Accept`** or **`Minor Revision`** is forbidden while any `major` finding in `docs/referee_findings.json` remains `open`.

## Required Sections in `docs/referee_report.md`

0. **Stamp Header (auto-inserted by `paper_state.py --stamp-referee`):** `<!-- manuscript-hash: ... -->`, `<!-- referee-stamped-at: ... -->`, `<!-- referee-models: ... -->`, `<!-- referee-claims: ... -->`.
1. **Overall Verdict** (`Accept` / `Minor Revision` / `Major Revision` / `Reject`).
2. **Top 3 Kill-Shots:** The 3 sharpest desk-reject weaknesses an *Annals* / *JFA* / *Calc. Var. PDE* referee would use to reject (required even under `Minor Revision`), each with `(file:line / label, mechanism, minimal fix)`.
3. **Editor Assessment (Novelty, Rename/Folklore & Positioning):** Direct comparison of the contribution statement against `docs/lit_matrix.md` **plus independent literature search queries** (each external ref tagged `[Verified DOI/arXiv/URL]` or `[From Memory — Needs API Check]`), Rename/Folklore check under neighboring fields' terminology, triviality/collapse check, Lean-scope overclaiming check, and honest venue calibration. (Human confirmation recorded in `docs/novelty_signoff.json` for `--level submit`.)
4. **Major Issues & Disposition Ledger:** Each `M*` with exact file, line/equation, quantifier self-check (if `BROKEN`), concrete fix, and status synced with `docs/referee_findings.json` (`open` / `fixed` / `rebutted` / `deferred`).
5. **Claim-by-Claim Audit Table (100% Coverage):** Markdown table listing EVERY `\label{thm:|lem:|prop:|cor:...}` with status (`VERIFIED` / `GAP` / `BROKEN` / `UNVERIFIED`) and 1-line check note (plus `Round N Anti-Band-Aid Audit` on Round `N >= 2`).
6. **Blind Proof Reconstruction Notes (Tier 0 vs. Tier 1):** Separate Tier 0 and Tier 1 summaries (including `Top 3 Kill-Shots (Blind)`), where the blind prover got stuck or required extra hypotheses, which lemmas emerged as the core creative steps, whether `04_proofs.tex` genuinely resolves those points, and **Canary outcome** (`hit` / `miss` / `none`, `canary_id`, mutation type — without leaking the canary position into blind packs).
7. **Lean Back-Translation Comparison (if applicable):** Structured 6-field output from the isolated Lean-only subagent compared against `.tex` by Referee C.
8. **Minor Issues & Notation Discrepancies.**
9. **Verification Summary & Residual Risk (`L0–L4`):** Output summary of `check_citations.py`, `verify_bib.py`, `attribution_audit.py`, `claims_audit.py`, `build_latex.py`, `lean_audit.py --build`, `referee_findings.py --audit`, `referee_assurance.py` (residual-risk table + top-10 Human Escalation Shortlist), Active Falsification test cases + hand-verified constants, and Referee B counterexample search domain + minimum safety margin.
