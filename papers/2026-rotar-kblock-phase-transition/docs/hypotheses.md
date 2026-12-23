# Hypotheses, Non-Vacuity & Ablation — Sharp k-Block Phase Transitions in Wasserstein-1 and Improved Kolmogorov Bounds under the Truncated Rotar Functional

## Table A — Non-Vacuity

<!-- nonvacuity:start -->
| Claim | Statement hash | Context hash | Evidence | Notes |
| :--- | :--- | :--- | :--- | :--- |
| `thm:W1_kblock_phase` | 81116d714653 | 4500f501d752 | py:code/python/verify_core_lemmas.py | Witnessed by i.i.d. Rademacher and Y_r^{otimes k} (c_0 = 1/k) |
| `thm:k2_bilinear_key` | 84128f93cfc8 | 4500f501d752 | py:code/python/verify_core_lemmas.py | Witnessed by Y_{r1}, Y_{r2} with theta_1 = theta_2 = 1/2 |
| `thm:k4_kolmogorov` | dcf56289c46e | 4500f501d752 | py:code/python/verify_core_lemmas.py | Witnessed by i.i.d. Rademacher m = 4 (c_0 = 1/4) |
| `thm:subadditivity` | 2631ec72c364 | 8f9aab5e9098 | py:code/python/verify_core_lemmas.py | Witnessed by m=2 and SkewBern(q) construction |
<!-- nonvacuity:end -->

## Table B — Hypothesis Ablation

<!-- ablation:start -->
| Claim | Hypothesis | Statement hash | Context hash | Verdict | Evidence | Decision | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `thm:W1_kblock_phase` | `ass:k_block` | 81116d714653 | 4500f501d752 | needed | py:code/python/verify_core_lemmas.py | — | Without k >= 3 blocks of variance >= c_0, exponent drops to 1/2 (k=1) or 3/4 (k=2) on Y_r^{otimes k} |
| `thm:k2_bilinear_key` | `ass:k_block` | 84128f93cfc8 | 4500f501d752 | needed | py:code/python/verify_core_lemmas.py | — | L_b = (2 pi Theta_b)^{-1/2} diverges as c_0 -> 0 |
| `thm:k4_kolmogorov` | `ass:k_block` | dcf56289c46e | 4500f501d752 | needed | py:code/python/verify_core_lemmas.py | — | Requires k = 4 blocks with Theta_b >= c_0 to apply k=3 W_1 bound plus 4th-block smoothing |
| `thm:subadditivity` | `ass:k_block` | 2631ec72c364 | 8f9aab5e9098 | needed | py:code/python/verify_core_lemmas.py | — | Needed for part (iii)(b)-(c) scaling by Theta_b >= c_0; parts (i)-(ii) do not require it |
<!-- ablation:end -->
