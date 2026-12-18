# Proof Map & Lean Verification Plan — Sharp Non-Asymptotic Interpolation Exponents under the Truncated Rotar Functional

Lean module: `Papers.Y2026SharpRotarExponents` (`~/lean_workspace/Papers/Y2026SharpRotarExponents`)  
Default paper tier: **Tier 2**

## Claims ledger (machine-readable)

Checked by `shared/scripts/claims_audit.py` and the Stop hook. Every `\label{thm:|lem:|prop:|cor:|conj:|claim:...}` in the manuscript needs one row.

Status tokens (comma separated): `stated`, `conjecture`, `sketch`, `proved`, `cited`, `py-checked`, `lean-t1`, `lean-t2`, `lean-t3`, `referee-reviewed`.

> **Transparency note on status tokens:** `proved` refers solely to an analytic proof written in the LaTeX manuscript (not formal verification in Lean); `py-checked` denotes numerical sanity checks rather than proofs; `referee-reviewed` is an internal harness workflow token recording cross-model AI adversarial checks archived in `docs/referee_report.md` and does **not** signify external human journal peer review.

<!-- claims-ledger:start -->
| Label | Kind | Statement hash | Context hash | Status | Check script | Lean symbol | External sources | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `lem:triangle_weight` | lemma | `a73497a6d569` | `611a740c6489` | proved, py-checked, referee-reviewed | `code/python/verify_rotar_upper.py` | — | — | 4-case elementary proof of $\int_0^a (a-t)w(x_0+t)\,dt \ge a^4/36$ for $a \in (0, 3/2)$ |
| `lem:cf_ibp` | lemma | `4f42bdc2f029` | `611a740c6489` | proved, py-checked, referee-reviewed | `code/python/verify_rotar_sums.py` | — | — | Second-moment $L^1$ integrability, moment-matching integrals, and Lebesgue--Stieltjes CF IBP bound |
| `thm:w1_upper` | theorem | `fe6adcfae70c` | `611a740c6489` | proved, py-checked, referee-reviewed | `code/python/verify_rotar_upper.py` | — | — | Exact $\Delta \le (36\varphi(0)^3)^{1/4}\kappa_1^{1/4}$ and $W_1 \le C_{W_1}\kappa_1^{1/2} \le \sqrt{8}\kappa_1^{1/2}$ on $\mathcal{S}_2$ |
| `thm:sharp_lower` | theorem | `97aa3962500f` | `611a740c6489` | proved, py-checked, referee-reviewed | `code/python/verify_rotar_surgery.py` | — | — | Local variance-matched surgery $Y_r$ ($r \in (0, 1/5]$) and minimax order on $\mathcal{S}_2$ |
| `thm:k_block_es` | theorem | `50b2243f317d` | `611a740c6489` | proved, py-checked, referee-reviewed | `code/python/verify_rotar_sums.py` | — | `esseen1945` [Ch. II, Thm. 2a] | Universal $m\ge 1$ bound $C_1\tilde{\kappa}_m^{1/4}$ and $k$-block bound $C(k,c_0)\tilde{\kappa}_m^{k/(3k+1)}$ under (A) |
| `prop:k_block_lower` | proposition | `cd7bc0afa019` | `611a740c6489` | proved, py-checked, referee-reviewed | `code/python/verify_rotar_sums.py` | — | — | $k$-block lower bounds via $Y_r^{\otimes k}$ and Rademacher arrays proving ceiling $\gamma \le \min(k/4, 1)$ |
| `conj:k_block_phase` | conjecture | `0311b83b6c28` | `611a740c6489` | conjecture | — | — | — | Open $k$-block phase transition under collective-scale $\tilde{\kappa}_m$ |
<!-- claims-ledger:end -->

## Detailed proof map (human-readable)

| Result ID | LaTeX Label | Short Statement | Lean Tier Target (1/2/3) | Lean File / Symbol | Back-translated? | Status | Notes / Mathlib Gaps |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `Lemma 4.1` | `lem:triangle_weight` | Weighted-triangle boundary-crossing bound ($\ge a^4/36$ for $a < 3/2$) | Tier 2 | Case 1 polynomial identity/lower bound in `CoreLemmas.lean` | N/A (algebraic only) | Proved (LaTeX); numerically checked by `verify_rotar_upper.py` | Analytic integral/derivative cases proved by hand in LaTeX |
| `Lemma 4.2` | `lem:cf_ibp` | Second-moment $D, xD \in L^1$, moment-matching zeros, and Lebesgue--Stieltjes CF IBP | Tier 2 | — | N/A | Proved (LaTeX); numerically checked by `verify_rotar_sums.py` | Tonelli + Fubini on $[-R, R]$ + DCT as $R \to \infty$ |
| `Theorem 3.1` | `thm:w1_upper` | Sharp $\Delta \lesssim \kappa_1^{1/4}$ and $W_1 \le C_{W_1}\kappa_1^{1/2}$ on $\mathcal{S}_2$ | Tier 2 | Two-region algebraic split in `CoreLemmas.lean` | N/A (algebraic only) | Proved (LaTeX); numerically checked by `verify_rotar_upper.py` | Self-contained Cantelli + Lemma 4.1 + smooth cutoff $(1-x^2/\rho^2)_+$ |
| `Theorem 3.2` | `thm:sharp_lower` | Sharp minimax-order lower bounds via surgery $Y_r$ on $\mathcal{S}_2$ | Tier 2 | Variance-matching algebra in `CoreLemmas.lean` | N/A (algebraic only) | Proved (LaTeX); numerically checked by `verify_rotar_surgery.py` and `verify_rotar_upper.py` | Explicit 4-branch $F_{Y_r}$; uniform constants verified on $(0, 1/5]$ |
| `Theorem 3.3` | `thm:k_block_es` | Universal $m \ge 1$ ($\tilde{\kappa}_m^{1/4}$) and $k$-block ($\tilde{\kappa}_m^{k/(3k+1)}$) Kolmogorov bounds under $\tilde{\kappa}_m$ | Tier 2 | — | N/A | Proved (LaTeX); numerically checked by `verify_rotar_sums.py` | Lemma 4.2 + multilinear expansion + Esseen smoothing + exponent bookkeeping |
| `Proposition 3.4` | `prop:k_block_lower` | $k$-block lower bounds via $Y_r^{\otimes k}$ and Rademacher arrays ($\gamma \le \min(k/4, 1)$) | Tier 2 | — | N/A | Proved (LaTeX); numerically checked by `verify_rotar_sums.py` | Atomic jump $\ge p_0^k/(k+1)$ + Rademacher linear ceiling |
| `Conjecture 3.5` | `conj:k_block_phase` | $k$-block phase transition under $\tilde{\kappa}_m$ | Tier 1 | — | N/A | Conjecture | Non-Feller $S=\{1,\dots,k\}$ real-space convolution open |
