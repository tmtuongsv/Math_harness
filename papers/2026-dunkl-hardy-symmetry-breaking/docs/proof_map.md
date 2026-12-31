# Proof Map & Lean Verification Plan — Sharp Symmetrization Thresholds and Concave-Envelope Characterization for Weighted Dunkl Hardy Inequalities

Lean module: `Papers.Y2026DunklHardySymmetryBreaking` (`~/lean_workspace/Papers/Y2026DunklHardySymmetryBreaking`)  
Default paper tier: **Tier 2** (isolated auxiliary elementary algebraic, list, 1D-concavity, and rational-function inequalities in `CoreLemmas.lean`; no Dunkl operators, root systems, Sobolev spaces, or Dirichlet forms are formalized in Lean 4)

## Claims ledger (machine-readable)

<!-- claims-ledger:start -->
| Label | Kind | Statement hash | Context hash | Status | Check script | Lean symbol | External sources | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `lem:weighted_identities` | lemma | `6304a85004f3` | `fefe7561ca3e` | proved, py-checked | `code/python/verify_symbolic.py` | — | `Velicu2020JFA` Lemma~3.1; `DaiXu2015` Ch.~3 Sec.~3.1; `Rosler2003` Sec.~2 | Weighted mode diag, jump-kernel identity, $\Lipc$ & $H_{k,0}^1$ closability/density |
| `lem:spectral_threshold` | lemma | `b377c4013264` | `31bd241ef17c` | proved, py-checked, lean-t2 | `code/python/verify_symbolic.py` | `first_mode_strict_ratio` | `Humphreys1990` Sec.~2.2; `DaiXu2015` Ch.~3 Sec.~3.1 | $\mu_\chi \le n\opnorm{M_k}$, degree-1 attainment, $\acrit \ge 1 + \frac{N-1}{2\gamma_k}$ (Lean checks auxiliary scalar/list steps) |
| `thm:signed_symmetrization` | theorem | `43eb21ebe567` | `b7b193348c6a` | proved, py-checked | `code/python/verify_symbolic.py` | — | `NguyenNguyenPham2025` Thm~1.2 | Sharp signed-$W$ threshold $rV' \le \acrit(R,k)V$ |
| `thm:concave_nsc` | theorem | `36907b1b3b45` | `902d580bb224` | proved, py-checked, lean-t2 | `code/python/verify_symbolic.py` | `concave_harnack_bound` | `MazyaVerbitsky2002`; `PinchoverTintarev2006`; `DevyverFraasPinchover2014` | Concave-envelope duality, exact $W \ge 0$ NSC, dichotomy, analytic 3(c) (Lean checks auxiliary 1D concave Harnack bound) |
| `prop:markov_threshold` | proposition | `194dd998749b` | `7b4035b7b31c` | proved, py-checked | `code/python/verify_symbolic.py` | — | `FukushimaOshimaTakeda2011` Thms~1.4.1--1.4.2; `Velicu2022EJP` | Exact Beurling--Deny / Markov threshold $rV' \le V$ on $\Lipc$ & finite shells |
| `cor:bessel_defect` | corollary | `e4468904dbd3` | `01e95a2ce372` | proved, py-checked | `code/python/verify_symbolic.py` | — | `NguyenNguyenPham2025` Thm~1.1 | Bessel-pair Dunkl Hardy with angular defect $\Phi_V$ |
| `cor:power_weights` | corollary | `0bde6a7db0ee` | `f64778f71c3f` | proved, py-checked, lean-t2 | `code/python/verify_symbolic.py` | `power_mode_const_nonneg` | `Velicu2021CCM`; `GesztesyPang2025` | Sharp power constants, non-attainment on $\RR^N\setminus\{0\}$, shell extremizers (Lean checks auxiliary completed-square identity & $n \ge 1$ nonnegativity) |
| `prop:coxeter_table` | proposition | `84e6ad091a3a` | `9e2232d0ba0f` | proved, py-checked, lean-t2 | `code/python/verify_symbolic.py` | `coxeter_bn_acrit` | `Humphreys1990` | Explicit classical Coxeter thresholds (Lean checks rational simplifications for $A_{N-1}$ ambient, $B_N$, $D_N$, plus cascade step) |
<!-- claims-ledger:end -->

## Detailed proof map (human-readable)

> Isolated elementary algebraic, $\pm 1$-list, 1D-concavity, and rational-function inequalities are proved with **zero `sorry`** at **Tier 2** in `CoreLemmas.lean` (verified by `#print axioms` and Round 1 blind Lean-to-English back-translation). No Dunkl operators, root systems, reflection representations, spherical $h$-harmonics, Sobolev spaces, or Dirichlet forms are formalized in Lean 4 (Mathlib4 `v4.36.0` lacks Dunkl operators and spherical $h$-harmonics); all full proofs reside in Sections 4–5 of the manuscript.

| Result ID | LaTeX Label | Short Statement | Lean Tier Target (1/2/3) | Lean File / Symbol | Back-translated? | Status | Notes / Mathlib Gaps |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `Lemma 2.2` | `lem:weighted_identities` | Weighted mode diag, jump kernel, $H_{k,0}^1$ closability & density | Analytic (LaTeX + Py) | — | N/A | Proved + Py | Mathlib lacks Dunkl operators & $h$-harmonics |
| `Lemma 2.3` | `lem:spectral_threshold` | $\mu_\chi \le n\opnorm{M_k}$, $\acrit = (d_k-1)/\opnorm{M_k}$ | Tier 2 (Auxiliary scalar/list checks) + Analytic | `CoreLemmas.lean`: `involution_prod_union_bound`, `first_mode_strict_ratio`, `acrit_gt_one_of_N_ge_two` | Yes (Round 1 blind Lean audit) | Proved + Py + Lean T2 (aux) | Isolated scalar/list inequalities only (0 `sorry`, standard axioms); representation/tensor embedding proved in Section 4 |
| `Theorem 3.1` | `thm:signed_symmetrization` | Exact signed-$W$ threshold $rV' \le \acrit V$ | Analytic (LaTeX + Py) | — | N/A | Proved + Py | Infinite-dim Dunkl $h$-harmonics |
| `Theorem 3.3` | `thm:concave_nsc` | Concave-envelope duality & exact $W \ge 0$ NSC | Tier 2 (Auxiliary 1D Harnack check) + Analytic | `CoreLemmas.lean`: `concave_harnack_bound` | Yes (Round 1 blind Lean audit) | Proved + Py + Lean T2 (aux) | Isolated 1D concave Harnack bound only (0 `sorry`); duality, dichotomy & analytic 3(c) proved in Section 4 |
| `Proposition 3.5` | `prop:markov_threshold` | Beurling--Deny / Markov threshold $rV' \le V$ | Analytic (LaTeX + Py) | — | N/A | Proved + Py | Mathlib lacks Dirichlet forms |
| `Corollary 3.7` | `cor:bessel_defect` | Angular-defect Bessel-pair inequality | Analytic (LaTeX + Py) | — | N/A | Proved + Py | Follows from Lemma 2.2 + 1D Picone |
| `Corollary 3.8` | `cor:power_weights` | Power-weighted constants & shell extremizers | Tier 2 (Auxiliary algebraic check) + Analytic | `CoreLemmas.lean`: `power_mode_const_eq`, `power_mode_const_nonneg` | Yes (Round 1 blind Lean audit) | Proved + Py + Lean T2 (aux) | Completed-square identity & $n \ge 1$ nonnegativity only (0 `sorry`); Hardy bounds & extremizers proved in Section 4 |
| `Proposition 5.1` | `prop:coxeter_table` | Classical Coxeter thresholds ($A, B, D, I_2, \ZZ_2^N$) | Tier 2 (Auxiliary rational checks) + Analytic | `CoreLemmas.lean`: `coxeter_an_ambient_acrit`, `coxeter_bn_acrit`, `coxeter_dn_acrit` (plus `z2n_cascade_step` for Example 5.2) | Yes (Round 1 blind Lean audit) | Proved + Py + Lean T2 (aux) | Rational-function simplifications for 3 of 8 rows only (0 `sorry`); root counting & full Table 1 proved in Section 5 |
