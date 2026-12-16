# Hypotheses, Non-Vacuity & Ablation — Sharp Non-Asymptotic Interpolation Exponents under the Truncated Rotar Functional

Checked by `shared/scripts/claims_audit.py` (HARNESS v3).

## Table A — Non-Vacuity

<!-- nonvacuity:start -->
| Claim | Statement hash | Context hash | Evidence | Notes |
| :--- | :--- | :--- | :--- | :--- |
| `thm:w1_upper` | `fe6adcfae70c` | `b920bdd19630` | py:code/python/verify_rotar_upper.py | Verified on 200 standardized discrete laws in $\mathcal{S}_2$ |
| `thm:sharp_lower` | `8d85377416ea` | `b920bdd19630` | py:code/python/verify_rotar_surgery.py | Explicit Gaussian surgery $Y_r \in \mathcal{S}_2$ with $\mathrm{Var}(Y_r)=1$ for $r \in (0, 1/5]$ |
| `thm:k_block_es` | `d88c6d306706` | `b920bdd19630` | py:code/python/verify_rotar_sums.py | Verified on i.i.d. Rademacher ($m=4,16,64$) and non-Feller 2-block $(Y_{0.05}+Z')/\sqrt{2}$ |
<!-- nonvacuity:end -->

## Table B — Hypothesis Ablation

<!-- ablation:start -->
| Claim | Hypothesis | Statement hash | Context hash | Verdict | Evidence | Decision | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `thm:w1_upper` | `inline:standardized-S2` | `fe6adcfae70c` | `b920bdd19630` | needed | py:code/python/verify_rotar_upper.py | — | Cantelli bound $d_K < 0.58$ and $\kappa_1 \le 1$ require $\mathbb{E}[X]=0, \mathrm{Var}(X)=1$ |
| `thm:k_block_es` | `inline:k-block-partition` | `d88c6d306706` | `b920bdd19630` | needed | py:code/python/verify_rotar_surgery.py | — | Without $k \ge 2$ blocks ($k=1$), $Y_r$ saturates at exponent $1/4 < k/(3k+1)$ |
<!-- ablation:end -->
