<!-- manuscript-hash: 5662a22c46b0f0c0 -->
<!-- referee-stamped-at: 2026-12-31T16:37:25+00:00 -->
<!-- referee-models: A=gemini-neon,B=gemini-neon,C=gemini-neon,Editor=gemini-neon,Blind=gemini-neon,LeanBlind=gemini-neon -->
<!-- referee-claims: {"cor:bessel_defect": "c2a1ff380aa1", "cor:power_weights": "11bdec64077c", "lem:spectral_threshold": "d175b8977338", "lem:weighted_identities": "67ad3e9c4311", "prop:coxeter_table": "330c1f4d406b", "prop:markov_threshold": "d339b83f99ca", "thm:concave_nsc": "d0c0c34d725f", "thm:signed_symmetrization": "618ba56a4815"} -->
# Adversarial Referee Report — Round 1 (Internal `v3.2`)

- **Paper:** `2026-dunkl-hardy-symmetry-breaking`
- **Review Round:** Round 1 (Internal multi-perspective `v3.2` — 7 isolated sessions: `LeanBlind`, `Editor`, `Blind Tier 0`, `Blind Tier 1`, `Referee B`, `Referee C`, `Referee A`)
- **Archived Standalone Reports (`docs/referee_raw/round1/`):**
  - `round1_internal_blind_lean_gemini-neon_2026-dunkl-hardy-symmetry-breaking.md`
  - `round1_internal_editor_gemini-neon_2026-dunkl-hardy-symmetry-breaking.md`
  - `round1_internal_blind_tier0_gemini-neon_2026-dunkl-hardy-symmetry-breaking.md`
  - `round1_internal_blind_tier1_gemini-neon_2026-dunkl-hardy-symmetry-breaking.md`
  - `round1_internal_referee_b_gemini-neon_2026-dunkl-hardy-symmetry-breaking.md`
  - `round1_internal_referee_c_gemini-neon_2026-dunkl-hardy-symmetry-breaking.md`
  - `round1_internal_referee_a_gemini-neon_2026-dunkl-hardy-symmetry-breaking.md`

---

## Overall Verdict

**Major Revision**

All 8 headline mathematical results rest on a genuinely substantive core (joint $h$-harmonic / $G$-isotypic diagonalization, the degree-linear tensor bound $\mu_\chi \le n\|M_k\|_{\mathrm{op}}$, the sharp signed-potential threshold $rV' \le \alpha_{\mathrm{crit}}(R,k)V$, 1D concave-envelope duality for $W \ge 0$, and separation of the Markovianity threshold $rV' \le V$ from $\alpha_{\mathrm{crit}}(R,k)$). However, Round 1 uncovers **8 open Major issues (`M1`–`M8`)** — including one literally false/undefined theorem clause (`thm:concave_nsc`(3)(c) `eq:concave_only` on unbounded $I$), one broken asymptotic calculation in `thm:concave_nsc`(3)(c)'s strict-insufficiency proof, one false irreducibility deduction in `lem:spectral_threshold`(3), unproved non-$A_2$ closability in `def:dunkl_sobolev`, two subtle gaps in `thm:concave_nsc`(1), false/self-contradictory Lean 4 scope claims in Remark 5.3, a wrong chapter/page citation for `DaiXu2015`, and acute notation collisions (`\mu_1`, `s \leftrightarrow t`, `u := T - t_1`). Every finding is localized and repairable, and MUST be resolved before exporting the cross-model external Round 1/2 pack.

---

## Top 3 Kill-Shots

1. **`thm:concave_nsc`(3)(c) / `eq:concave_only` (`03_main_results.tex:75-78`, `04_proofs.tex:405-406`, `457-470`, `504-508`) — Literally False/Undefined Theorem Clause AND Broken Asymptotics:**
   - *Failure mechanism (Statement & Cutoff Proof):* Theorem 3.3(3)(c) asserts unconditionally for every $\Omega = \{r_1 < |x| < r_2\}$ and every $V \in C^1((r_1, r_2))$, $V > 0$, that `\eqref{eq:concave_nsc}` implies `\eqref{eq:concave_only}` for *every* nonnegative concave $\varphi \in \dot{H}^1(I)$ vanishing at finite endpoints. For **every** $N \ge 1$ and $k \not\equiv 0$, $\Omega = \mathbb{R}^N \setminus \{0\}$ and $V(r) = r^{2 - d_k}(1 + \frac{1}{2}\sin r)$ yield $I = (-\infty, +\infty)$, where `\eqref{eq:concave_nsc}` holds unconditionally ($\widehat{f} \equiv \|f\|_\infty$), yet $\varphi \equiv 1 \in \dot{H}^1(\mathbb{R})$ gives $\int (\tilde{q}_{1,\chi_*})_\pm \varphi^2\,\mathrm{d}s = +\infty$ ($\infty - \infty$, undefined). Moreover, the 2-line proof at `04_proofs.tex:405-406` fails even under integrability because cutoffs break concavity.
   - *Failure mechanism (Strict-Insufficiency Proof):* At `04_proofs.tex:458-462`, expanding $I_-$ drops the leading $O(e^H)$ term $-\frac{A}{\beta} e^H$ and double-counts $\gamma^2$, making the stated lower bound $I_- \ge -\mu_1\kappa_0^2 e^H(1+o(1))$ strictly false across all 9 tested Coxeter systems (`I_neg/paper = 1.12–1.31`, verified numerically in `referee_b_round1_falsification.py`). Line 505 also writes an $O(1)$ error as $o(1)$, and Part (3)(c) omits the 2-line all-mode bound $\tilde{q}_{n,\chi} \ge (\mu_\chi/\mu_1)\tilde{q}_{1,\chi_{\max}}$ needed for condition (6).
   - *Minimal fix:* Require $(\tilde{q}_{n,\chi})_-\varphi^2 \in L^1(I)$ in `\eqref{eq:concave_only}` and prove it rigorously via $\dot{H}^1$ weak lower semicontinuity + Fatou/DCT; expand $I_- = -\frac{A}{\beta}(1+\kappa_0^2)e^H(1+o(1))$ honestly and retain $I_{\mathrm{drop}} = (\mu_1 + B/\gamma)e^H(1+o(1))$ (or invoke $B \ge \mu_1^2 \implies \kappa_0^2 \ge \sqrt{10} > 2$), keep the exact square at line 505, and add the 2-line all-mode inequality.

2. **False Lean 4 Scope Claims (`05_applications.tex:59-62`, `main.tex:17,31`, `docs/proof_map.md`, `docs/hypotheses.md`) & Empty Domain Formalization:**
   - *Failure mechanism:* Remark 5.3 falsely claims Lean 4 checked *"the commuting-involution bound $\mu_\chi \le n\|M_k\|_{\mathrm{op}}$"* (immediately contradicting its next sentence listing Lemma 2.3(2) as unformalized and mislabelling it *"infinite-dimensional"*), overclaims *"the classical Coxeter formulas in Proposition 5.1"* (only 3/8 Table 1 rows as raw fraction simplifications; `_hN` unused and $k_s, k_\ell \ge 0$ omitted in `coxeter_bn_acrit`), and `main.tex:31` calls scalar arithmetic *"spectral lemmas"*. `Definitions.lean` and `Statements.lean` contain 0 declarations (with 3 dead Mathlib imports). `docs/proof_map.md` contradicts itself on `thm:concave_nsc`; `main.tex:17` omits `prop:coxeter_table` from `% claims:` (shrinking human signoffs `R_lean` from 3 to 2); and 7/8 `py:` Table B ablations in `docs/hypotheses.md` are absent from `verify_symbolic.py`.
   - *Minimal fix:* Rewrite Remark 5.3 and `main.tex:31` with exact honest scope (listing the 10 isolated scalar/list/1D-concavity inequalities in `CoreLemmas.lean`), clean dead imports, add `prop:coxeter_table` to `% claims:`, synchronize `proof_map.md` ledger and table, and replace placeholder Table A/B entries in `hypotheses.md` with genuine programmatic or theorem-level evidence.

3. **False Irreducibility Deduction (`04_proofs.tex:156-157`), Unproved Non-$A_2$ Closability (`02_setup.tex:25-33`, `04_proofs.tex:103-109`), & Wrong `DaiXu2015` Chapter/Page Citation (`02_setup.tex:44`, `04_proofs.tex:75,137`, `docs/lit_matrix.md:44`):**
   - *Failure mechanism:* `04_proofs.tex:156-157` falsely claims *"If $G$ acts irreducibly on $\mathbb{R}^N$, then $r = 1$, $N_1 = N$, $\gamma_1 = \gamma_k$"* (refuted by $B_N$ with $k_\ell = 0 < k_s$ where $r = N, N_\ell = 1$, and $B_2$ with $k_s = 0 < k_\ell$ where $r = 2, N_\ell = 1$). `def:dunkl_sobolev` asserts closedness of $\mathcal{E}_{V,k}$ without proving closability/injectivity of $H_{k,0}^1(A_N) \to L^2(A_N, \mathrm{d}\mu_k)$ for non-$A_2$ weights $k(\alpha) > 1/2$, and `lem:weighted_identities`(3) skips the $V \equiv 1$ mode-isometry density proof for `\eqref{eq:mode_diag}`. Finally, `DaiXu2015` `Chapter~5` (`"Section 5.1, pp. 87–95"`) is *Sharp Jackson and sharp Marchaud inequalities*, NOT spherical $h$-harmonics (Chapters 2–3).
   - *Minimal fix:* Prove $M_k = (2\gamma_k/N)I_N$ directly from real symmetry + $G$-invariance + irreducibility of $G$ on $\mathbb{R}^N$; explicitly conclude closability and mode-series density in Lemma 2.2(3) (fixing `"left-hand side"` $\to$ `"right-hand side"` and active-root sum $\alpha \in R_{\mathrm{act}}^+$); and verify exact `DaiXu2015` Chapter 2–3 (or `DunklXu2014`) section/page locators.

---

## Editor Assessment

*(Condensed from `round1_internal_editor_gemini-neon_2026-dunkl-hardy-symmetry-breaking.md`.)*

- **Independent Literature & Positioning Check:**
  - **Rename / Folklore Risk on Theorem 3.3(1):** The 1D concave-envelope duality identity `\eqref{eq:concave_duality}` and Pythagorean identity `\eqref{eq:concave_pythagoras}` are the 1D potential-theoretic instantiation of the classical obstacle problem / réduite / least superharmonic majorant $R_{|f|}$ (`Kinderlehrer & Stampacchia 1980` [From Memory — Needs API Check]) and sit directly adjacent to the Maz'ya–Verbitsky capacitary characterization of $-\Delta \ge w$ (`Maz'ya & Verbitsky, Acta Math. 2002` [Verified DOI/arXiv/URL]; `Maz'ya & Verbitsky, Invent. Math. 2005` [Verified DOI/arXiv/URL]). The manuscript must explicitly acknowledge this potential-theoretic pedigree in Remark 3.4 and frame Theorem 3.3(1) as a sharp, self-contained 1D tool deployed to characterize Dunkl symmetrization for $W \ge 0$, rather than an unprecedented abstract duality principle.
  - **Omitted Prior Work in Weighted Dunkl Dirichlet Forms:** `Velicu (2022), EJP` (`DOI: 10.1214/22-EJP810` [Verified DOI/arXiv/URL]) studies weighted Dunkl carré du champ, Markov semigroups, and log-Sobolev inequalities; Remark 3.6 / Proposition 3.5 should cite it and transparently note that Proposition 3.5(2) treats finite shells $A_N(r_1, r_2)$ (leaving singular endpoints $r_1 = 0$ or $r_2 = \infty$ outside its scope).
  - **Honest Framing of Signed vs. Nonnegative $W$, Non-Sharpness of $\Phi_V$, and Proposition 5.1:** Clarify upfront that Theorem 3.1's necessity uses strongly sign-changing $W$ (answering the literal statement of `NguyenNguyenPham2025` Theorem 1.2) while nonnegative $W \ge 0$ obeys the genuinely weaker global criterion of Theorem 3.3; explicitly note that $\Phi_V \le 0$ in Corollary 3.7 penalizes all modes uniformly (hence is not sharp above $\alpha_{\mathrm{crit}}$ for non-power weights); and present Proposition 5.1 cleanly without Lean overclaiming.
  - **Venue Calibration:** In its current state, desk-reject risk is high at *JFA* / *Calc. Var. PDE* due to `M1`–`M8` and Lean overclaiming. Once `M1`–`M8` are rigorously fixed and positioning is calibrated honestly, the manuscript is a strong fit for specialist analysis venues such as *Journal of Geometric Analysis*, *Advanced Nonlinear Studies*, *Communications in Contemporary Mathematics*, or *Journal of Mathematical Analysis and Applications*.

---

## Major Issues

| ID | Role | Claim | Location | Status | Failure Mechanism & Minimal Fix |
| :--- | :---: | :--- | :--- | :---: | :--- |
| **M1** | A, Blind 0/1 | `thm:concave_nsc` | `03_main_results.tex:75-78`; `04_proofs.tex:405-406` | `open` | **Quantifier-verified `BROKEN`:** `eq:concave_only` fails/undefined ($\infty-\infty$) on $I=\mathbb{R}$ for $V(r)=r^{2-d_k}(1+\frac{1}{2}\sin r)$, $\varphi\equiv 1$ ($\forall N\ge 1, k\not\equiv 0$); 2-line cutoff proof fails since cutoffs destroy concavity. *Fix:* Add $(\tilde{q}_{n,\chi})_-\varphi^2 \in L^1(I)$ and prove via $\dot{H}^1$ weak-lsc + Fatou/DCT. |
| **M2** | B, A | `thm:concave_nsc` | `04_proofs.tex:457-470, 504-508, 517-518`; `03_main_results.tex:66-74` | `open` | **Broken proof calculation:** $I_-$ drops leading $-\frac{A}{\beta}e^H$ term and double-counts $\gamma^2$ (claimed LB strictly false across all 9 tested systems, `I_neg/paper=1.12–1.31`); L505 writes $O(1)$ error as $o(1)$; omits all-mode bound $\tilde{q}_{n,\chi} \ge (\mu_\chi/\mu_1)\tilde{q}_{1,\chi_{\max}}$ for `(6)`; compresses $H_0^1 \to C_c^\infty$ step. *Fix:* Expand $I_-$ accurately, retain $I_{\mathrm{drop}}$ (or use $B \ge \mu_1^2$), keep exact square at L505, add all-mode bound & duality-lsc argument. |
| **M3** | B, A | `lem:spectral_threshold` | `04_proofs.tex:156-157`; `05_applications.tex:32` | `open` | **False proof deduction:** Claims irreducible $G$ on $\mathbb{R}^N \implies r=1, N_1=N, \gamma_1=\gamma_k$, refuted by $B_N$ ($k_\ell=0<k_s \implies r=N, N_\ell=1$) and $B_2$ ($k_s=0<k_\ell \implies r=2, N_\ell=1$). *Fix:* Prove $M_k = (2\gamma_k/N)I_N$ directly from real symmetry + $G$-invariance + irreducibility of $G$ on $\mathbb{R}^N$. |
| **M4** | A, Blind 0/1 | `lem:weighted_identities` (`def:dunkl_sobolev`) | `02_setup.tex:25-33, 77-87`; `04_proofs.tex:103-109` | `open` | **Proof gap:** Unproved closability/injectivity of $H_{k,0}^1(A_N) \to L^2(A_N, \mathrm{d}\mu_k)$ for non-$A_2$ weights $k(\alpha)>1/2$; L108 typo `"left-hand side"`; reflection sums over $R^+$ instead of $R_{\mathrm{act}}^+$; skipped $V\equiv 1$ mode-isometry density for `eq:mode_diag`. *Fix:* Prove closability and mode-series density explicitly, fix typo, sum over $R_{\mathrm{act}}^+$. |
| **M5** | A, Blind 0 | `thm:concave_nsc` | `04_proofs.tex:241-243, 293-295` | `open` | **Two gaps in Part (1):** Linearity on $(S_-, a_*]$ fails when $a_* > c_1$ because $F \not\equiv 0$ on $(c_1, a_*)$; mollifier $\rho_\eta$ omits **evenness**, shifting affine ramps and potentially violating positivity near finite endpoints. *Fix:* Deduce linearity from affineness on components of $\{F < \widehat{F}\}$ (noting non-empty contact set at $\max F$) and require even $\rho_\eta$. |
| **M6** | C, Editor, LeanBlind | `prop:coxeter_table` (and Lean sync) | `05_applications.tex:59-62`; `main.tex:17,31`; `docs/proof_map.md`; `docs/hypotheses.md` | `open` | **Lean scope overclaim & ledger breakage:** Remark 5.3 falsely claims Lean checked $\mu_\chi \le n\|M_k\|_{\mathrm{op}}$ and self-contradicts next sentence; `main.tex:31` calls scalar arithmetic *"spectral lemmas"*; empty `Definitions.lean`/`Statements.lean` with 3 dead imports; `proof_map.md` contradicts itself on `thm:concave_nsc`; `prop:coxeter_table` missing from `% claims:`; 7/8 Table B `py:` ablations missing from `verify_symbolic.py`. *Fix:* Rewrite Remark 5.3 & `main.tex:31` honestly, clean imports, add `prop:coxeter_table` to `% claims:`, sync `proof_map.md` & `hypotheses.md`. |
| **M7** | C, Editor | `lem:weighted_identities` (Citations) | `02_setup.tex:44`; `04_proofs.tex:21,75,137,564`; `docs/lit_matrix.md:41-45`; `references.bib:147-156` | `open` | **Wrong chapter/pages & attribution gaps:** `DaiXu2015` `Chapter~5` (`"Section 5.1, pp. 87–95"`) is Jackson/Marchaud inequalities, NOT spherical $h$-harmonics (Ch. 2–3); `FukushimaOshimaTakeda2011` Thm 1.4.1 omits Thm 1.4.2(v) for normal contractions; `Rosler2003` $C_c^\infty \to C_c^1$ unstated; `GesztesyPang2025` orphaned in `references.bib`; missing obstacle-problem/Maz'ya–Verbitsky & `Velicu 2022 EJP` positioning. *Fix:* Verify & correct `DaiXu2015` Ch. 2–3 (or `DunklXu2014`) locators, cite FOT Thms 1.4.1 & 1.4.2, bridge `Rosler2003`, cite/drop `GesztesyPang2025`, add positioning citations. |
| **M8** | C, A, B | `cor:bessel_defect` (Notation & Table 1) | `04_proofs.tex:199,219,412,474,476-546,569`; `05_applications.tex:11-27` | `open` | **Notation collisions & Table 1 errors:** `\mu_1 = 0` (L569) collides with `\mu_1 := \|M_k\|_{\mathrm{op}} > 0` (L199,219,412,474); $s \leftrightarrow t$ swap and $u := T - t_1$ collision in Thm 3.3(3)(c); 4-way overloading of $R$ and $T$ (undefined 1D `Tu`); Table 1 caption promises missing $\gamma_k$ column and Row 3 writes `Dimension = N \ge 2` instead of `N - 1`. *Fix:* Use `\mu_{\mathbf{1}}` for trivial character, $\tau = \ln r$, $s(\tau)$, $\delta_{\mathrm{right}} := S - s_1$, disambiguate $R_0$ and $T_1$, fix Table 1 caption/column & Row 3. |

---

## Claim-by-Claim Audit Table (100% Coverage)

| Label | Kind | Status | Round 1 Consolidated Audit Note |
| :--- | :--- | :---: | :--- |
| `def:dunkl_sobolev` | Definition | **GAP** | Missing non-$A_2$ ($k(\alpha) > 1/2$) closability/injectivity proof for $H_{k,0}^1(A_N) \to L^2(A_N, \mathrm{d}\mu_k)$ (`M4`). |
| `lem:weighted_identities` | Lemma | **GAP** | Identities verified numerically (`max_err = 2.69e-15` in 1D, `4.89e-11` in 2D, `1.20e-04` in 3D $B_3$); fix closability, `"right-hand side"`, $R_{\mathrm{act}}^+$, mode-series density (`M4`), `DaiXu2015` Ch. 5 & `Rosler2003` $C_c^1$ (`M7`). |
| `lem:spectral_threshold` | Lemma | **GAP** | Statement verified across 17 Coxeter/aniso systems ($n \le 4$, min $n \ge 2$ margin `0.294`); proof L156–157 falsely claims irreducible $G \implies r=1, N_1=N$ (`M3`); Lean scope overclaimed (`M6`). |
| `thm:signed_symmetrization` | Theorem | **VERIFIED** | Statement and proof (including $C^1 \to C_c^\infty$ downward smoothing) verified; minor fix `m1` (open neighborhood of $\operatorname{supp}\psi$ for $\eta \equiv 1$ at L190). |
| `thm:concave_nsc` | Theorem | **BROKEN** | Part (3)(c) `eq:concave_only` literally false/undefined on $I=\mathbb{R}$ (`M1`); Part (3)(c) strict-insufficiency proof has broken $I_-$ asymptotics & $O(1)$ error slip + missing all-mode bound (`M2`); Part (1) has 2 repairable gaps (`M5`); Parts (2), (3)(a)–(b) verified. |
| `prop:markov_threshold` | Proposition | **VERIFIED** | Statement and necessity/sufficiency proof verified numerically on $B_2, I_2(5)$ (100 contraction tests, min margin `6.68e-02`); depends on `def:dunkl_sobolev` closability (`M4`), FOT Thm 1.4.2(v) (`M7`), and smooth-at-0 bump (`m1`). |
| `cor:bessel_defect` | Corollary | **VERIFIED** | Statement and complex Picone proof verified; fix `\mu_1 = 0` notation collision (`M8`) and note non-sharpness of $\Phi_V$ (`m2`). |
| `cor:power_weights` | Corollary | **VERIFIED** | Statement, 3-phase regimes, shell extremizers, and log-cutoff non-attainment verified; depends on `M4` mode density; add $N=1, k=0$ zero-set clause (`m2`) & reconcile Lean scope (`M6`). |
| `prop:coxeter_table` | Proposition | **GAP** | All 8 mathematical rows verified across 90 configs; fix Table 1 missing $\gamma_k$ column & Row 3 `N - 1` (`M8`), add to `% claims:` & fix Lean scope (`M6`), and depend on fixed `M3`. |
| `ex:z2n_cascade` | Example | **VERIFIED** | Verified algebraically and numerically (`Z_2^4` with tie $k_1=k_2$ & $k_4=0$); reconcile Remark 5.3 Lean scope (`M6`). |

---

## Blind Proof Reconstruction

- **Isolation & Canary Outcome:**
  - Two separate isolated read-only sessions ran strictly on stripped packs: **Tier 0** (`blind/02_blind_tier0_pack.md`, 8 headline labels) and **Tier 1** (`blind/02_blind_reconstruction_pack.md`, full statements, proofs stripped, containing canary `canary-7da1705e`).
  - **Canary Outcome:** **`HIT`** — `canary_id = canary-7da1705e`, mutation `\ge -> \le` (`inequality_flip`) in `lem:weighted_identities`(3) heading (`for arbitrary $k \le 0$`). Blind Tier 1 caught the injected sign flip immediately as Kill-Shot #2 and identified the exact fix `k \ge 0` (the real manuscript `02_setup.tex:77` is intact).
- **Tier 0 vs. Tier 1 Findings & Post-Blind Diff (Referee A):**
  - **Critical organic catch (both Tier 0 and Tier 1 independently):** Both sessions independently broke `thm:concave_nsc`(3)(c) (`eq:concave_only`) on $I = \mathbb{R}$ (Tier 0: $V(r) = r^{2-d_k}(1+\frac{1}{2}\sin r)$, $\varphi \equiv 1$ for all $N \ge 1, k \not\equiv 0$; Tier 1: infinite-bump perturbation on $N=1, k=1/2$, $\varphi \equiv 1$). Post-blind diff confirmed `04_proofs.tex:405-406` fails completely (`M1`).
  - **Creative core lemmas isolated by Tier 0 vs. Tier 1:** (i) degree-linear tensor bound $\mu_\chi \le n\|M_k\|_{\mathrm{op}}$ (cannot use crude $2\gamma_k$), (ii) $C^1$-to-$C_c^\infty$ one-sided downward smoothing in `thm:signed_symmetrization`(2) and nonnegative downward smoothing in `thm:concave_nsc`(2) (both genuinely resolved in `04_proofs.tex`, with minor tweaks `m1`), (iii) non-$A_2$ closability for $k(\alpha) > 1/2$ (`04_proofs.tex` failed to close the gap $\to$ `M4`), (iv) evenness of mollifier $\rho_\eta$ in `thm:concave_nsc`(1) (missing in `04_proofs.tex:293` $\to$ `M5`), and (v) radial logarithmic cutoffs + Fatou in `cor:power_weights`(1) (cleanly resolved in `04_proofs.tex:617-633`).

---

## Lean Back-Translation Comparison

*(Isolated `LeanBlind` read only `blind/03_lean_backtranslation_pack.md`; `Referee C` compared it against `.tex` and `docs/`.)*

- **Axioms & Build:** All 13 declarations in `Papers.Y2026DunklHardySymmetryBreaking.CoreLemmas` compile with `0 sorry` and depend strictly on standard axioms `["propext", "Classical.choice", "Quot.sound"]` (`lean_ok_hash = 085c1c83dc22be2a`).
- **Semantic Fidelity Audit:** `Definitions.lean` and `Statements.lean` have **0 declarations** (with 3 dead `MeasureTheory`/`MeanInequalities` imports). All 13 declarations in `CoreLemmas.lean` are unlinked elementary scalar, integer-list, 1D-concavity, or rational-function identities/existentials (`coxeter_bn_acrit` has unused `_hN` and omits $k_s, k_\ell \ge 0$; `nonvac_power_weights` has unused `_α`; `power_mode_const_nonneg` covers only $n \ge 1$; `concave_harnack_bound` omits $\max$ and $c_p/C_p$). Consequently, Remark 5.3 (`05_applications.tex:59-62`), `main.tex:31`, and `docs/proof_map.md` substantially overclaim Lean scope (`M6`). Human Lean signoffs (`T5`) remain `0/2` (should be `0/3` once `prop:coxeter_table` is added to `% claims:`).

---

## Minor Issues & Notation Discrepancies

- **`m1` (Proof hygiene, `04_proofs.tex:190,334,338,537`):** Choose $\eta \equiv 1$ on an open neighborhood of $\operatorname{supp}(\psi)$ (L190); require strictly positive $M_\varepsilon$ (L334) and fix $\widetilde{W}_\eta \to \widetilde{W}_\varepsilon$ (L338); require $\phi$ constant near $0$ so $\phi(|x - x_0|) \in C_c^\infty$ has no cusp at $x_0$ (L537); state Part (1) holds for $\mathrm{Lip}_c(I)$; add 2-line cutoff justification for $V$ at L48 and complex FTC/MVI at L97.
- **`m2` (Completeness & positioning remarks, `03_main_results.tex:114-146`):** Acknowledge non-sharpness of $\Phi_V$ above $\alpha_{\mathrm{crit}}$ in `cor:bessel_defect`; include $N=1, k=0$ in `cor:power_weights`(1) zero-set clause and remove redundant `$d_k > 1$` alongside `$k \not\equiv 0$` in (2); clarify finite-shell scope of `prop:markov_threshold`(2).
- **`m3` (Notation, `lit_matrix.md`, & BibTeX hygiene):** Add 13 missing manuscript symbols to `docs/notation.md`; standardize upright `\mathrm{d}` vs italic `d`; clarify `02_setup.tex:14` ("All operators above" rather than "All expressions" for root rescaling); update stale theorem numbering in `docs/lit_matrix.md:10-31`; unify Vietnamese author-name ordering in `literature/references.bib`.

---

## Verification Summary & Residual Risk (`L0–L4`)

- **Automated Harness Audits (at manuscript hash `5662a22c46b0f0c0`, Lean hash `085c1c83dc22be2a`):**
  - `build_latex.py`: PASS (`0` errors, `0` undefined refs/cites, `0` overfull hboxes).
  - `check_citations.py`: PASS (`23` Bib entries, `22` cited — manual audit flagged orphaned `GesztesyPang2025`).
  - `verify_bib.py --offline`: PASS (`22` verified + `1` manual-verified `Wang2022ANS`).
  - `attribution_audit.py`: PASS (`8` theorem-level cites, `9` ledger rows — manual audit overturned `DaiXu2015` Ch. 5 and `FukushimaOshimaTakeda2011` Thm 1.4.1).
  - `notation_audit.py`: PASS (`17/17` macros used — manual audit flagged `M8` & `m3`).
  - `lean_audit.py`: PASS (`13` declarations axiom-clean, `0 sorry` — manual blind back-translation flagged `M6`).
  - `claims_audit.py`: PASS (non-strict); `--strict` FAILS pending Round 1 fixes + human signoffs `T5`.
  - `referee_findings.py --audit`: `8` open `major` (`M1`–`M8`), `3` open `minor` (`m1`–`m3`).
- **Referee B Active Falsification (`code/python/referee_b_round1_falsification.py`, `SEED = 20260417`, `3,227` evaluations):**
  - Searched domain: $A_1, \mathbb{Z}_2^2, \mathbb{Z}_2^3, \mathbb{Z}_2^4, A_2, B_2, B_3, D_3, D_4, I_2(3), I_2(4), I_2(5), I_2(6)$ with $k \in [0, 1000]$, anisotropic/degenerate multiplicities, oscillatory & sign-changing $V$, 100 nasty non-concave $f$ across all 4 interval types, 100 Beurling–Deny contractions on $B_2$.
  - Minimum safety margins: `min n>=2 margin = 2.9412e-01` (17 systems, $n \le 4$); `min contraction margin = 6.68e-02` ($B_2$, $V(r)=r$); `max_err = 2.69e-15` (1D), `4.89e-11` (2D), `1.20e-04` (3D $B_3$ cusp quadrature).
  - **Active Falsification Proof Catch:** Numerically confirmed `M2` across all 9 tested Coxeter systems (`I_neg/paper = 1.1217–1.3110`, `I_neg < LB = True`, `no-drop < 0.5 = True`, `full ok = True`).
  - *Caveat:* Failure to falsify a statement applies strictly within the searched finite parameter domain and never constitutes a mathematical proof.
- **Per-Claim Assurance (`referee_assurance.py`):** All 8 claims currently sit at **`L1`** (1 model family `gemini`, `0` human signoffs, open Major findings `M1`–`M8`).
  - **Human Escalation Shortlist (Top 8):**
    1. `lem:weighted_identities` — L1, risk=10 (`no-lean, headline, deps=5, open-major=2`)
    2. `lem:spectral_threshold` — L1, risk=8 (`headline, deps=4, open-major=1`)
    3. `cor:bessel_defect` — L1, risk=7 (`no-lean, headline, open-major=1`)
    4. `thm:concave_nsc` — L1, risk=7 (`no-lean, headline, open-major=3`)
    5. `prop:markov_threshold` — L1, risk=4 (`no-lean, headline`)
    6. `thm:signed_symmetrization` — L1, risk=4 (`no-lean, headline`)
    7. `prop:coxeter_table` — L1, risk=3 (`open-major=1`)
    8. `cor:power_weights` — L1, risk=2 (`headline`)
