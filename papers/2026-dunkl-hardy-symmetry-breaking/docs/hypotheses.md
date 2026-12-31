# Hypotheses, Non-Vacuity & Ablation — Sharp Symmetrization Thresholds and Concave-Envelope Characterization for Weighted Dunkl Hardy Inequalities

Checked by `shared/scripts/claims_audit.py`.

## Table A — Non-Vacuity

<!-- nonvacuity:start -->
| Claim | Statement hash | Context hash | Evidence | Notes |
| :--- | :--- | :--- | :--- | :--- |
| `lem:weighted_identities` | `6304a85004f3` | `fefe7561ca3e` | `py:code/python/verify_symbolic.py` | Verified on $A_2$ ($N=2, k=0.7$), $V(r) = e^{0.8r}$, complex $u \in \Cc(A_2(1,2))$ (genuine $C_c^\infty$ bump $\exp(-0.25/(t(1-t)))$) |
| `lem:spectral_threshold` | `b377c4013264` | `31bd241ef17c` | `lean:nonvac_spectral_threshold` | Named Lean satisfiability witness for `first_mode_strict_ratio` ($d_k=6, M=2, \mu=2, n=2$); concrete root-system realizations verified in `verify_symbolic.py` |
| `thm:signed_symmetrization` | `43eb21ebe567` | `b7b193348c6a` | `py:code/python/verify_symbolic.py` | Verified on $\ZZ_2^2$ ($d_k=6, \acrit=2.5$) with $V(r) = r^3$ on $[1,2]$ |
| `thm:concave_nsc` | `36907b1b3b45` | `902d580bb224` | `py:code/python/verify_symbolic.py` | Verified across 6 Coxeter systems ($A_1, \ZZ_2^2, A_2, B_3, D_4$) including corrected `M2` asymptotics |
| `prop:markov_threshold` | `194dd998749b` | `7b4035b7b31c` | `py:code/python/verify_symbolic.py` | Verified on $B_2$ root geometry and $N=1$ non-pointwise dominance example |
| `cor:bessel_defect` | `e4468904dbd3` | `01e95a2ce372` | `py:code/python/verify_symbolic.py` | Verified on $\ZZ_2^2$ ($d_k=6, \acrit=2.5$) for $\alpha \in \{0, 1, 2.5, 3\}$ |
| `cor:power_weights` | `0bde6a7db0ee` | `f64778f71c3f` | `lean:nonvac_power_weights` | Named Lean satisfiability witness for `power_mode_const_nonneg` ($d_k=6, \mu=2, n=1$); concrete power-weight regimes verified in `verify_symbolic.py` |
| `prop:coxeter_table` | `84e6ad091a3a` | `9e2232d0ba0f` | `lean:nonvac_coxeter_table` | Named Lean satisfiability witness for `coxeter_bn_acrit` ($N=3, k_s=1, k_\ell=1$); all 8 Table 1 rows verified numerically in `verify_symbolic.py` |
<!-- nonvacuity:end -->

## Table B — Hypothesis Ablation

<!-- ablation:start -->
| Claim | Hypothesis | Statement hash | Context hash | Verdict | Evidence | Decision | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `lem:weighted_identities` | `inline:V_ACloc` | `6304a85004f3` | `fefe7561ca3e` | needed | `py:code/python/verify_symbolic.py` | — | Step weight $V(r) = 1 + \mathbf{1}_{r > 1.5} \notin \ACloc$ creates missing Dirac mass $-4k f_1(1.5)^2 1.5^{2k-1}$ in~\eqref{eq:jump_kernel} (tested in `verify_hypothesis_ablations`) |
| `lem:spectral_threshold` | `inline:k_nonzero` | `b377c4013264` | `31bd241ef17c` | needed | `py:code/python/verify_symbolic.py` | — | For $k \equiv 0$, $M_k = 0$ and $\opnorm{M_k} = 0$, so the infimum over $\{\mu_\chi > 0\}$ is empty ($\acrit := +\infty$) |
| `thm:signed_symmetrization` | `inline:signed_W` | `43eb21ebe567` | `b7b193348c6a` | needed | `py:code/python/verify_symbolic.py` | — | Necessity of $rV' \le \acrit V$ fails when $W$ is restricted to $W \ge 0$ (Theorem~\ref{thm:concave_nsc}(3)(b); explicit $\delta_{\max} > 0$ verified in `verify_hypothesis_ablations`) |
| `thm:concave_nsc` | `inline:W_nonneg` | `36907b1b3b45` | `902d580bb224` | needed | `py:code/python/verify_symbolic.py` | — | Concave-envelope duality holds for $W \ge 0$; signed Picone potentials break symmetrization on narrow local crossings where all $W \ge 0$ preserve it |
| `thm:concave_nsc` | `inline:k_nonzero_part3` | `36907b1b3b45` | `902d580bb224` | needed | `py:code/python/verify_symbolic.py` | — | Crossing $\acrit(R, k) < \infty$ requires $k \not\equiv 0$ (for $k \equiv 0$, $M_k = 0$ and $\acrit = +\infty$) |
| `thm:concave_nsc` | `inline:L1_neg_part_3c` | `36907b1b3b45` | `902d580bb224` | needed | `py:code/python/verify_symbolic.py` | — | Without $(\tilde{q}_{n,\chi})_-\varphi^2 \in L^1(I)$, $V(r) = r^{2-d_k}(1+\frac{1}{2}\sin r)$ on $\RR^N \setminus \{0\}$ with $\varphi \equiv 1$ gives an undefined $\infty - \infty$ integral in~\eqref{eq:concave_only} |
| `prop:markov_threshold` | `inline:k_nonzero` | `194dd998749b` | `7b4035b7b31c` | needed | `py:code/python/verify_symbolic.py` | — | For $k \equiv 0$, $\Eform(\lvert u \rvert) = \Eform(u)$ holds identically even for $V(r) = r^5$ ($rV'/V = 5 > 1$, verified in `verify_hypothesis_ablations`) |
| `cor:bessel_defect` | `inline:bessel_pair_phi` | `e4468904dbd3` | `01e95a2ce372` | needed | `cite:NguyenNguyenPham2025` | — | Positive solution $\varphi$ with $r^{d_k-1}V\varphi' \in C^1$ justifies the 1D Picone identity |
| `cor:power_weights` | `inline:finite_shell_part2` | `0bde6a7db0ee` | `f64778f71c3f` | needed | `py:code/python/verify_symbolic.py` | — | Shell extremizers are attained only on bounded shells $0 < r_1 < r_2 < \infty$ ($\pi^2/L^2 > 0 \to 0$ as $L \to \infty$); on $\RR^N \setminus \{0\}$ non-attainment holds |
| `prop:coxeter_table` | `inline:m_ge_4_even` | `84e6ad091a3a` | `9e2232d0ba0f` | needed | `py:code/python/verify_symbolic.py` | — | For even $m = 2$ ($I_2(2) = \ZZ_2^2$), $G$ is reducible on $\RR^2$ and $\opnorm{M_k} = 2\max(k_1, k_2) \neq k_1 + k_2$ when $k_1 \neq k_2$ |
<!-- ablation:end -->
