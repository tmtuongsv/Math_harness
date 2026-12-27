# Hypotheses, Non-Vacuity & Ablation — Sharp k-Block Phase Transitions in Wasserstein-1 and Improved Kolmogorov Bounds under the Truncated Rotar Functional

## Table A — Non-Vacuity

<!-- nonvacuity:start -->
| Claim | Statement hash | Context hash | Evidence | Notes |
| :--- | :--- | :--- | :--- | :--- |
| `thm:W1_kblock_phase` | `f2d22e0c6fd1` | `06805e596e9b` | py:code/python/verify_core_lemmas.py | Witnessed by i.i.d. Rademacher and Y_r^{otimes k} (c_0 = 1/k) |
| `prop:kolmogorov_lower` | `cdd08ed1cf00` | `bbbe671ac682` | py:code/python/verify_core_lemmas.py | Witnessed by Y_r^{otimes k} (r in (0, 1/5]) and i.i.d. Rademacher arrays |
| `thm:k2_bilinear_key` | `4fc4fbca5c32` | `976e8bd06f6c` | py:code/python/verify_core_lemmas.py | Witnessed by Y_{r1}, Y_{r2} with theta_1 = theta_2 = 1/2 |
| `thm:k4_kolmogorov` | `da6126270882` | `bbbe671ac682` | py:code/python/verify_core_lemmas.py | Witnessed by i.i.d. Rademacher m = 4 (c_0 = 1/4) |
| `prop:lattice_nogo` | `4025bac4cd69` | `bbbe671ac682` | py:code/python/verify_core_lemmas.py | Witnessed by variance-matched hZ Gaussian discretization (Sheppard -h^2/12) |
| `thm:subadditivity` | `c54f3f47e06c` | `9031a108ff2e` | py:code/python/verify_core_lemmas.py | Witnessed by m=2 and SkewBern(q) construction |
<!-- nonvacuity:end -->

## Table B — Hypothesis Ablation

<!-- ablation:start -->
| Claim | Hypothesis | Statement hash | Context hash | Verdict | Evidence | Decision | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `thm:W1_kblock_phase` | `ass:k_block` | `f2d22e0c6fd1` | `06805e596e9b` | needed | py:code/python/verify_core_lemmas.py | — | Without k >= 3 blocks of variance >= c_0, exponent drops to 1/2 (k=1) or 3/4 (k=2) on Y_r^{otimes k} |
| `prop:kolmogorov_lower` | `ass:k_block` | `cdd08ed1cf00` | `bbbe671ac682` | needed | py:code/python/verify_core_lemmas.py | — | Lower-bound ceiling min(k/4, 1) depends directly on the block count k and c_0 = 1/k |
| `thm:k2_bilinear_key` | `ass:k_block` | `4fc4fbca5c32` | `976e8bd06f6c` | needed | py:code/python/verify_core_lemmas.py | — | L_b = (2 pi Theta_b)^{-1/2} diverges as c_0 -> 0 |
| `thm:k4_kolmogorov` | `ass:k_block` | `da6126270882` | `bbbe671ac682` | needed | py:code/python/verify_core_lemmas.py | — | Requires k = 4 blocks with Theta_b >= c_0 to apply k=3 W_1 bound plus 4th-block smoothing |
| `prop:lattice_nogo` | `inline:h_small` | `4025bac4cd69` | `bbbe671ac682` | needed | py:code/python/verify_core_lemmas.py | — | Small mesh h > 0 required for IVT variance matching sigma_h^2 = 1/k - h^2/12 + O(h^4) > 0 |
| `thm:subadditivity` | `ass:k_block` | `c54f3f47e06c` | `9031a108ff2e` | needed | py:code/python/verify_core_lemmas.py | — | Needed for part (iii)(b)-(c) scaling by Theta_b >= c_0; parts (i)-(ii) do not require it |
<!-- ablation:end -->
