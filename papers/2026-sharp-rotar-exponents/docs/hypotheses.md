# Hypotheses, Non-Vacuity & Ablation — Sharp Non-Asymptotic Interpolation Exponents under the Truncated Rotar Functional

Checked by `shared/scripts/claims_audit.py` (HARNESS v3).

## Table A — Non-Vacuity

<!-- nonvacuity:start -->
| Claim | Statement hash | Context hash | Evidence | Notes |
| :--- | :--- | :--- | :--- | :--- |
| `thm:w1_upper` | `fe6adcfae70c` | `611a740c6489` | py:code/python/verify_rotar_upper.py | Verified on 200 standardized discrete laws in $\mathcal{S}_2$ |
| `thm:sharp_lower` | `97aa3962500f` | `611a740c6489` | py:code/python/verify_rotar_surgery.py | Explicit Gaussian surgery $Y_r \in \mathcal{S}_2$ with $\mathrm{Var}(Y_r)=1$ for $r \in (0, 1/5]$ |
| `thm:k_block_es` | `50b2243f317d` | `611a740c6489` | py:code/python/verify_rotar_sums.py | Verified on i.i.d. Rademacher ($m=4,16,64$) and non-Feller 2-block $(Y_{0.05}+Z')/\sqrt{2}$ |
| `prop:k_block_lower` | `cd7bc0afa019` | `611a740c6489` | py:code/python/verify_rotar_sums.py | Verified for $Y_r^{\otimes k}$ ($k=1,\dots,5$, $\eta \in [10^{-4}, 1]$) and $k$-block Rademacher arrays |
<!-- nonvacuity:end -->

## Table B — Hypothesis Ablation

<!-- ablation:start -->
| Claim | Hypothesis | Statement hash | Context hash | Verdict | Evidence | Decision | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `thm:w1_upper` | `inline:standardized-S2` | `fe6adcfae70c` | `611a740c6489` | needed | py:code/python/verify_rotar_upper.py | — | Cantelli bound $d_K < 0.58$ and $\kappa_1 \le 1$ require $\mathbb{E}[X]=0, \mathrm{Var}(X)=1$ |
| `thm:k_block_es` | `inline:k-block-partition` | `50b2243f317d` | `611a740c6489` | needed | py:code/python/verify_rotar_surgery.py | — | Without $k \ge 2$ blocks ($k=1$), $Y_r$ saturates at exponent $1/4 < k/(3k+1)$ |
<!-- ablation:end -->
