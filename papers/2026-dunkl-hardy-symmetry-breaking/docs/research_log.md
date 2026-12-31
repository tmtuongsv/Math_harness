# Research Log — Sharp Symmetrization Thresholds and Concave-Envelope Characterization for Weighted Dunkl Hardy Inequalities

Record hypotheses, symbolic checks, counterexamples, dead ends, and breakthroughs chronologically.

## 2026-12-31 — Project Initialized

- **Goal:** Establish problem setup, assumptions, and notation.
- **Next Steps:** Populate literature matrix in `docs/lit_matrix.md` and formalize Tier 1 statements in `Papers.Y2026DunklHardySymmetryBreaking.Statements`.

## 2026-12-31 — Promoted from Step 0 Idea (`ideas/2026-dunkl-hardy-symmetry-breaking`)

- Imported blueprint and brainstorming records from `ideas/2026-dunkl-hardy-symmetry-breaking/` after 3 rounds of external Step-0 novelty audits (16 external reviews across 4 model families, 0 false theorems).
- See `docs/idea_blueprint.md` and `docs/brainstorm_log.md` for candidate theorems, toy checks, and dead ends.

## 2026-12-31 — Full Manuscript Draft, Analytic Proof of Theorem 3.3(3)(c), and Tier 2 Lean Audit

- **Bibliography & Attribution:** Assembled 23 verified BibTeX entries (`verify_bib.py`: 22 Crossref/arXiv `verified`, 1 `manual-verified` for `Wang2022ANS` due to HTML `<i>` tags in Crossref XML). Completed `docs/lit_matrix.md` (`attribution_audit.py` PASSED) and `docs/notation.md` (`notation_audit.py` PASSED, 17/17 custom macros used).
- **Analytic Breakthrough (Theorem 3.3(3)(c)):** Replaced the Round 2/3 numerical grid demonstration (`min_entry(K) ~ 1e-6`) with a **100% closed-form analytic proof** valid for EVERY $N \ge 1$ and $k \not\equiv 0$ (zero numerical assistance): using $B := \lambda_1 + \mu_1(d_k - 2) > 0$ always, the 3-segment log-radial profile $h_\delta$ ($\beta = \max(10, 20B/\mu_1)$, $\kappa_0 = (10B/\mu_1^2)^{1/4}$, $\gamma = \kappa_0\beta$, $\Delta = \frac{3\mu_1\kappa_0^2}{2B}$, $D = H/2$, $H \to \infty$), a 3-line two-sign concavity lower bound gives $I_{\mathrm{bound}} \ge \frac{1}{2}\mu_1\kappa_0^2 e^H(1+o(1)) > 0$, while an explicit non-concave tent-cutoff $f_0$ yields $\mathrm{NSC}(f_0) \le -0.25\mu_1 < 0$.
- **LaTeX Build:** Completed `main.tex` + `sections/01_intro.tex` through `05_applications.tex` (28 pages, UFM Notice 2165/TB-ĐHTCM compliant). `build_latex.py` PASSED with **`Errors: 0 | Undef citations: 0 | Undef refs: 0 | Overfull hbox: 0`** (`manuscript_hash = 5662a22c46b0f0c0`).
- **Python & Lean 4 Tier 2 Verification:**
  - `code/python/verify_symbolic.py` pins all 8 claim hashes and PASSED via `run_py_check.py`.
  - `~/lean_workspace/Papers/Y2026DunklHardySymmetryBreaking/CoreLemmas.lean` proves 10 finite-dimensional algebraic/spectral/Harnack core lemmas + 3 named non-vacuity witnesses (`nonvac_spectral_threshold`, `nonvac_power_weights`, `nonvac_coxeter_table`) with **0 `sorry`** and standard axioms `[propext, Classical.choice, Quot.sound]` (`lean_audit.py --build` PASSED, 6761 jobs).
  - Independent blind Lean-to-English back-translation audit (`0d841baa`) verified alignment of all 13 theorems; polished `concave_harnack_bound` (removed redundant `hM : 0 ≤ M_J`) and `z2n_cascade_step` doc-comment, then re-verified via `lean_audit.py --build`.
- **Next Milestone:** Run internal/external `adversarial-referee` (Referees A/B/C + Editor + Blind Proof Reconstruction + external multi-family pack) and complete user interactive `signoff.py` for the 2 `R_lean` abstract claims (`lem:spectral_threshold`, `cor:power_weights`).

## 2026-12-31 — Round 1 Internal Adversarial Review (`v3.2`, 7 Isolated Sessions), Full Revision (`M1`–`M8`, `m1`–`m3`), and Round 2 External Pack Export

- **Round 1 Internal Review (`hash = 5662a22c46b0f0c0`, Verdict: `Major Revision`, Canary `canary-7da1705e` = `HIT`):** Completed all 7 isolated `v3.2` roles (`LeanBlind`, `Editor`, `Blind Tier 0`, `Blind Tier 1`, `Referee B`, `Referee C`, `Referee A`), archived verbatim in `docs/referee_raw/round1/`, logged in `docs/referee_events.jsonl`, and tracked in `docs/referee_findings.json` (8 Major `M1`–`M8`, 3 Minor `m1`–`m3`). `code/python/referee_b_round1_falsification.py` executed 3,227 adversarial evaluations (`SEED = 20260417`).
- **Mathematical & Rigor Fixes Closed (`0` open major):**
  - `M1`: Added $(\tilde{q}_{n,\chi})_-\varphi^2 \in L^1(I)$ to `thm:concave_nsc`(3)(c) `\eqref{eq:concave_only}` (resolving the $I = \mathbb{R}$, $V(r) = r^{2-d_k}(1+\frac{1}{2}\sin r)$, $\varphi \equiv 1$ counterexample) and replaced the broken 2-line cutoff argument with a rigorous $\dot{H}^1$ weak-lsc + MCT proof.
  - `M2`: Fixed the dropped $-\frac{A}{\beta}e^H$ leading term and double-counted $\gamma^2$ in `thm:concave_nsc`(3)(c)'s $I_-$ asymptotic, computed $I_{\mathrm{drop}} = (\mu_{\max} + B/\gamma)e^H(1+o(1))$ explicitly so $-\mu_{\max}e^H$ cancels identically, kept the exact square at the $f_0$ lower bound, added the 2-line all-mode domination `\eqref{eq:all_mode_dom}` for condition (6), and justified $H_0^1 \to C_c^\infty$ via weak lower semicontinuity.
  - `M3`: Replaced the false "$G$ irreducible $\implies r=1, N_1=N$" step in `lem:spectral_threshold`(3) with the direct Schur-lemma proof $M_k = (2\gamma_k/N)I_N$ (covering $B_N$ with $k_\ell=0$ and $B_2$ with $k_s=0$).
  - `M4`: Proved non-$A_2$ ($k(\alpha) > 1/2$) closability/injectivity of $H_{k,0}^1(A_N) \to L^2(A_N, \mathrm{d}\mu_k)$, fixed `"left-hand side"` $\to$ `"right-hand side"`, restricted reflection sums to $\alpha \in R_{\mathrm{act}}^+$, and proved mode-series density via the $V \equiv 1$ isometry.
  - `M5`: Reordered `thm:concave_nsc`(1) to prove component-wise affineness on $\{F < \widehat{F}\}$ before endpoint linearity, and required evenness of mollifier $\rho_\eta$.
  - `M6`–`M8` & `m1`–`m3`: Rewrote Remark 5.3 and AI disclosure with exact honest Lean scope; removed 3 unused Mathlib imports from `Definitions.lean` and tightened `coxeter_bn_acrit` & `nonvac_*` in `CoreLemmas.lean`; added `prop:coxeter_table` to `% claims:`; fixed `DaiXu2015` `Chapter~3, Section~3.1`, `FukushimaOshimaTakeda2011` `Theorems~1.4.1 and~1.4.2`, `Rosler2003` $C_c^1$ bridge, added verified `Velicu2022EJP` & `MazyaVerbitsky2002`, cited `GesztesyPang2025` & `Velicu2021CCM`; eliminated `\mu_1`, $s \leftrightarrow t$, $u$, $R$, $T$ notation collisions; added $\gamma_k$ column & Row 3 `N-1` fix to Table 1; upgraded `verify_symbolic.py` with a genuine $C_c^\infty$ bump (`rel_err = 8.05e-13`) and 6 programmatic Table B ablations.
- **Verification & Round 2 Pack (`hash = ec42002e898f5b2a`):** `build_latex` (`0` errors, `0` overfull), `verify_bib` (`25/25`), `check_citations` (`25/25` cited), `attribution_audit`, `notation_audit`, `run_py_check`, `lean_audit --build` (`13/13` axiom-clean, `0 sorry`), `claims_audit`, and `referee_findings --audit` (`0` open major) all PASSED. Exported Round 2 external cross-model pack at `docs/referee_pack/round2/`.
