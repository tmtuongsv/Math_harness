# Hypotheses, Non-Vacuity & Ablation — Sharp Symmetrization Thresholds and Concave-Envelope Characterization for Weighted Dunkl Hardy Inequalities

Checked by `shared/scripts/claims_audit.py`.

## Table A — Non-Vacuity

<!-- nonvacuity:start -->
| Claim | Statement hash | Context hash | Evidence | Notes |
| :--- | :--- | :--- | :--- | :--- |
| `lem:weighted_identities` | `ca9086416676` | `aa662aec4b20` | `py:code/python/verify_symbolic.py` | Verified on $A_2$ ($N=2, k=0.7$), $V(r) = e^{0.8r}$, complex $u \in \Cc(A_2(1,2))$ |
| `lem:spectral_threshold` | `9a8dc728fbdd` | `040c2a39944f` | `lean:nonvac_spectral_threshold` | Named Lean witness `nonvac_spectral_threshold` ($\ZZ_2^2$, $d_k=6, M=2, \mu=2, n=2$) |
| `thm:signed_symmetrization` | `43eb21ebe567` | `05fabfca6307` | `py:code/python/verify_symbolic.py` | Verified on $\ZZ_2^2$ ($d_k=6, \acrit=2.5$) with $V(r) = r^3$ on $[1,2]$ |
| `thm:concave_nsc` | `fc0ae5ebd095` | `8aa79f90820f` | `py:code/python/verify_symbolic.py` | Verified across 6 Coxeter systems ($A_1, \ZZ_2^2, A_2, B_3, D_4$) |
| `prop:markov_threshold` | `194dd998749b` | `7cb05a7883d1` | `py:code/python/verify_symbolic.py` | Verified on $B_2$ root geometry and $N=1$ non-pointwise dominance example |
| `cor:bessel_defect` | `cf2f13c519fa` | `86eff9149df3` | `py:code/python/verify_symbolic.py` | Verified on $\ZZ_2^2$ ($d_k=6, \acrit=2.5$) for $\alpha \in \{0, 1, 2.5, 3\}$ |
| `cor:power_weights` | `3a9b6494029b` | `91ede91d1bc6` | `lean:nonvac_power_weights` | Named Lean witness `nonvac_power_weights` ($d_k=6, \alpha=3, \mu=2, n=1$) |
| `prop:coxeter_table` | `84e6ad091a3a` | `4acda9512534` | `lean:nonvac_coxeter_table` | Named Lean witness `nonvac_coxeter_table` ($B_3$, $k_s=1, k_\ell=1$) |
<!-- nonvacuity:end -->

## Table B — Hypothesis Ablation

<!-- ablation:start -->
| Claim | Hypothesis | Statement hash | Context hash | Verdict | Evidence | Decision | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `lem:weighted_identities` | `inline:V_ACloc` | `ca9086416676` | `aa662aec4b20` | needed | `py:code/python/verify_symbolic.py` | — | $V' \in \Lloc$ is required for the $-\mu_\chi V'/r$ and $-V'/r$ jump terms |
| `lem:spectral_threshold` | `inline:k_nonzero` | `9a8dc728fbdd` | `040c2a39944f` | needed | `py:code/python/verify_symbolic.py` | — | For $k \equiv 0$, $\opnorm{M_k} = 0$ and the infimum is empty ($\acrit := +\infty$) |
| `thm:signed_symmetrization` | `inline:V_pos_C1` | `43eb21ebe567` | `05fabfca6307` | needed | `py:code/python/verify_symbolic.py` | — | $V > 0$ and $V \in C^1$ ensure continuity of $q_1$ for necessity localization |
| `thm:signed_symmetrization` | `inline:signed_W` | `43eb21ebe567` | `05fabfca6307` | needed | `py:code/python/verify_symbolic.py` | — | Necessity of $rV' \le \acrit V$ fails when $W$ is restricted to $W \ge 0$ (Theorem~\ref{thm:concave_nsc}(3)(b)) |
| `thm:concave_nsc` | `inline:W_nonneg` | `fc0ae5ebd095` | `8aa79f90820f` | needed | `py:code/python/verify_symbolic.py` | — | Concave-envelope duality holds specifically for nonnegative potentials $W \ge 0$ |
| `thm:concave_nsc` | `inline:k_nonzero_part3` | `fc0ae5ebd095` | `8aa79f90820f` | needed | `py:code/python/verify_symbolic.py` | — | Crossing $\acrit(R, k) < \infty$ requires $k \not\equiv 0$ |
| `prop:markov_threshold` | `inline:k_nonzero` | `194dd998749b` | `7cb05a7883d1` | needed | `py:code/python/verify_symbolic.py` | — | For $k \equiv 0$ the jump term vanishes and $\Eform( | u | ) = \Eform(u)$ holds for all $V > 0$ |
| `cor:bessel_defect` | `inline:bessel_pair_phi` | `cf2f13c519fa` | `86eff9149df3` | needed | `cite:NguyenNguyenPham2025` | — | Positive solution $\varphi$ with $r^{d_k-1}V\varphi' \in C^1$ justifies the 1D Picone identity |
| `cor:power_weights` | `inline:finite_shell_part2` | `3a9b6494029b` | `91ede91d1bc6` | needed | `py:code/python/verify_symbolic.py` | — | Shell extremizers are attained only on bounded shells $0 < r_1 < r_2 < \infty$; on $\RR^N \setminus \{0\}$ non-attainment holds |
<!-- ablation:end -->
