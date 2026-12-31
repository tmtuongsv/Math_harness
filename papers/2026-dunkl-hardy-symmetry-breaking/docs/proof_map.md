# Proof Map & Lean Verification Plan — Sharp Symmetrization Thresholds and Concave-Envelope Characterization for Weighted Dunkl Hardy Inequalities

Lean module: `Papers.Y2026DunklHardySymmetryBreaking` (`~/lean_workspace/Papers/Y2026DunklHardySymmetryBreaking`)  
Default paper tier: **Tier 2**

## Claims ledger (machine-readable)

<!-- claims-ledger:start -->
| Label | Kind | Statement hash | Context hash | Status | Check script | Lean symbol | External sources | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `lem:weighted_identities` | lemma | `ca9086416676` | `aa662aec4b20` | proved, py-checked | `code/python/verify_symbolic.py` | — | `Velicu2020JFA` Lemma~3.1; `DaiXu2015` Ch.~5; `Rosler2003` Sec.~2 | Weighted mode diag, jump-kernel identity, $\Lipc$ & $H_{k,0}^1$ closure |
| `lem:spectral_threshold` | lemma | `9a8dc728fbdd` | `040c2a39944f` | proved, py-checked, lean-t2 | `code/python/verify_symbolic.py` | `first_mode_strict_ratio` | `Humphreys1990` Sec.~2.2 | $\mu_\chi \le n\opnorm{M_k}$, degree-1 attainment, $\acrit \ge 1 + \frac{N-1}{2\gamma_k}$ |
| `thm:signed_symmetrization` | theorem | `43eb21ebe567` | `05fabfca6307` | proved, py-checked | `code/python/verify_symbolic.py` | — | `NguyenNguyenPham2025` Thm~1.2 | Sharp signed-$W$ threshold $rV' \le \acrit(R,k)V$ |
| `thm:concave_nsc` | theorem | `fc0ae5ebd095` | `8aa79f90820f` | proved, py-checked | `code/python/verify_symbolic.py` | — | `PinchoverTintarev2006`; `DevyverFraasPinchover2014` | Concave-envelope duality, exact $W \ge 0$ NSC, dichotomy, analytic 3(c) |
| `prop:markov_threshold` | proposition | `194dd998749b` | `7cb05a7883d1` | proved, py-checked | `code/python/verify_symbolic.py` | — | `FukushimaOshimaTakeda2011` Thm~1.4.1 | Exact Beurling--Deny / Markov threshold $rV' \le V$ |
| `cor:bessel_defect` | corollary | `cf2f13c519fa` | `86eff9149df3` | proved, py-checked | `code/python/verify_symbolic.py` | — | `NguyenNguyenPham2025` Thm~1.1 | Bessel-pair Dunkl Hardy with angular defect $\Phi_V$ |
| `cor:power_weights` | corollary | `3a9b6494029b` | `91ede91d1bc6` | proved, py-checked, lean-t2 | `code/python/verify_symbolic.py` | `power_mode_const_nonneg` | `Velicu2021CCM`; `GesztesyPang2025` | Sharp power constants, non-attainment on $\RR^N\setminus\{0\}$, shell extremizers |
| `prop:coxeter_table` | proposition | `84e6ad091a3a` | `4acda9512534` | proved, py-checked, lean-t2 | `code/python/verify_symbolic.py` | `coxeter_bn_acrit` | `Humphreys1990` | Explicit classical Coxeter thresholds ($A_1, A_{N-1}, B_N, D_N, I_2(m), \ZZ_2^N$) |
<!-- claims-ledger:end -->

## Detailed proof map (human-readable)

> Core finite-dimensional algebraic and spectral lemmas are proved with **zero `sorry`** at **Tier 2** in `CoreLemmas.lean` (verified by `#print axioms` and independent blind Lean-to-English back-translation). Infinite-dimensional functional-analytic and Dunkl $h$-harmonic theorems remain proved in full in LaTeX (Mathlib4 `v4.36.0` lacks Dunkl operators, spherical $h$-harmonics, and Dirichlet forms).

| Result ID | LaTeX Label | Short Statement | Lean Tier Target (1/2/3) | Lean File / Symbol | Back-translated? | Status | Notes / Mathlib Gaps |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `Lemma 2.2` | `lem:weighted_identities` | Weighted mode diag, jump kernel, $H_{k,0}^1$ closure | Analytic (LaTeX + Py) | — | N/A | Proved + Py | Mathlib lacks Dunkl operators & $h$-harmonics |
| `Lemma 2.3` | `lem:spectral_threshold` | $\mu_\chi \le n\opnorm{M_k}$, $\acrit = (d_k-1)/\opnorm{M_k}$ | Tier 2 (Core algebraic) | `CoreLemmas.lean`: `involution_prod_union_bound`, `first_mode_strict_ratio`, `acrit_gt_one_of_N_ge_two` | Yes (blind audit) | Proved + Py + Lean T2 | Self-contained algebraic/spectral core (0 `sorry`, standard axioms) |
| `Theorem 3.1` | `thm:signed_symmetrization` | Exact signed-$W$ threshold $rV' \le \acrit V$ | Analytic (LaTeX + Py) | — | N/A | Proved + Py | Infinite-dim Dunkl $h$-harmonics |
| `Theorem 3.3` | `thm:concave_nsc` | Concave-envelope duality & exact $W \ge 0$ NSC | Tier 2 (Harnack core) + Analytic | `CoreLemmas.lean`: `concave_harnack_bound` | Yes (blind audit) | Proved + Py + Lean T2 | Self-contained 1D concave Harnack bound (0 `sorry`) |
| `Proposition 3.5` | `prop:markov_threshold` | Beurling--Deny / Markov threshold $rV' \le V$ | Analytic (LaTeX + Py) | — | N/A | Proved + Py | Mathlib lacks Dirichlet forms |
| `Corollary 3.7` | `cor:bessel_defect` | Angular-defect Bessel-pair inequality | Analytic (LaTeX + Py) | — | N/A | Proved + Py | Follows from Lemma 2.2 + 1D Picone |
| `Corollary 3.8` | `cor:power_weights` | Power-weighted constants & shell extremizers | Tier 2 (Core algebraic) | `CoreLemmas.lean`: `power_mode_const_eq`, `power_mode_const_nonneg` | Yes (blind audit) | Proved + Py + Lean T2 | Completed-square algebraic core (0 `sorry`) |
| `Proposition 5.1` | `prop:coxeter_table` | Classical Coxeter thresholds ($A, B, D, I_2, \ZZ_2^N$) | Tier 2 (Core algebraic) | `CoreLemmas.lean`: `coxeter_an_ambient_acrit`, `coxeter_bn_acrit`, `coxeter_dn_acrit`, `z2n_cascade_step` | Yes (blind audit) | Proved + Py + Lean T2 | Classical Coxeter identities & cascade monotonicity (0 `sorry`) |
