# Proof Map & Lean Verification Plan — Sharp Non-Asymptotic Interpolation Exponents under the Truncated Rotar Functional

Lean module: `Papers.Y2026SharpRotarExponents` (`~/lean_workspace/Papers/Y2026SharpRotarExponents`)  
Default paper tier: **Tier 2**

## Claims ledger (machine-readable)

Checked by `shared/scripts/claims_audit.py` and the Stop hook. Every `\label{thm:|lem:|prop:|cor:|conj:|claim:...}` in the manuscript needs one row.

Status tokens (comma separated): `stated`, `conjecture`, `sketch`, `proved`, `cited`, `py-checked`, `lean-t1`, `lean-t2`, `lean-t3`, `referee-reviewed`.

<!-- claims-ledger:start -->
| Label | Kind | Statement hash | Context hash | Status | Check script | Lean symbol | External sources | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `lem:triangle_weight` | lemma | `a73497a6d569` | `b920bdd19630` | proved, py-checked, referee-reviewed | `code/python/verify_rotar_upper.py` | — | — | 4-case elementary proof of $\int_0^a (a-t)w(x_0+t)\,dt \ge a^4/36$ for $a \in (0, 3/2)$ |
| `thm:w1_upper` | theorem | `fe6adcfae70c` | `b920bdd19630` | proved, py-checked, referee-reviewed | `code/python/verify_rotar_upper.py` | — | — | Exact $\Delta \le (36\varphi(0)^3)^{1/4}\kappa_1^{1/4}$ and $W_1 \le C_{W_1}\kappa_1^{1/2} \le \sqrt{8}\kappa_1^{1/2}$ on $\mathcal{S}_2$ |
| `thm:sharp_lower` | theorem | `8d85377416ea` | `b920bdd19630` | proved, py-checked, referee-reviewed | `code/python/verify_rotar_surgery.py` | — | — | Local variance-matched surgery $Y_r$ and minimax order on $\mathcal{S}_2$ (also checked in `verify_rotar_upper.py`) |
| `thm:k_block_es` | theorem | `d88c6d306706` | `b920bdd19630` | proved, py-checked | `code/python/verify_rotar_sums.py` | — | `esseen1945` [Ch. II, Thm. 2a] | Universal $m\ge 1$ bound $C_1\tilde{\kappa}_m^{1/4}$ and $k$-block bound $C(k,c_0)\tilde{\kappa}_m^{k/(3k+1)}$ under (A) |
| `conj:k_block_phase` | conjecture | `beae2c159957` | `b920bdd19630` | conjecture | — | — | — | Open $k$-block quantized phase transition under collective-scale $\tilde{\kappa}_m$ |
<!-- claims-ledger:end -->

## Detailed proof map (human-readable)

| Result ID | LaTeX Label | Short Statement | Lean Tier Target (1/2/3) | Lean File / Symbol | Back-translated? | Status | Notes / Mathlib Gaps |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `Lemma 4.1` | `lem:triangle_weight` | Weighted-triangle boundary-crossing bound ($\ge a^4/36$ for $a < 3/2$) | Tier 2 | Algebraic case 1 in `CoreLemmas.lean` | Pending | Proved (LaTeX); numerically checked by `verify_rotar_upper.py` | Analytic integral/derivative cases not yet formalized in Lean |
| `Theorem 3.1` | `thm:w1_upper` | Sharp $\Delta \lesssim \kappa_1^{1/4}$ and $W_1 \le C_{W_1}\kappa_1^{1/2}$ on $\mathcal{S}_2$ | Tier 2 | Algebraic split in `CoreLemmas.lean` | Pending | Proved (LaTeX); numerically checked by `verify_rotar_upper.py` | Self-contained Cantelli + Lemma 4.1 + smooth cutoff $(1-x^2/\rho^2)_+$ |
| `Theorem 3.2` | `thm:sharp_lower` | Exact minimax lower bounds via surgery $Y_r$ on $\mathcal{S}_2$ | Tier 2 | Algebraic variance/scale in `CoreLemmas.lean` | Pending | Proved (LaTeX); numerically checked by `verify_rotar_surgery.py` and `verify_rotar_upper.py` | Uniform constants verified on $(0, 1/5]$ |
| `Theorem 3.3` | `thm:k_block_es` | Universal $m \ge 1$ ($\tilde{\kappa}_m^{1/4}$) and $k$-block ($\tilde{\kappa}_m^{k/(3k+1)}$) Kolmogorov bounds under $\tilde{\kappa}_m$ | Tier 2 | — | N/A | Proved (LaTeX); numerically checked by `verify_rotar_sums.py` | CF integration-by-parts + multilinear expansion + Esseen smoothing |
| `Conjecture 3.4` | `conj:k_block_phase` | $k$-block phase transition under $\tilde{\kappa}_m$ | Tier 1 | — | N/A | Conjecture | Non-Feller $S=\{1,\dots,k\}$ convolution open |
