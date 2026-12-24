# Hypotheses, Non-Vacuity & Ablation — Non-asymptotic bounds for the random Rotar central limit theorem via Trotter operators

Checked by `shared/scripts/claims_audit.py` (HARNESS v3).

## Table A — Non-Vacuity

<!-- nonvacuity:start -->
| Claim | Statement hash | Context hash | Evidence | Notes |
| :--- | :--- | :--- | :--- | :--- |
| `lem:equiv_char` | `ac6368e42bd1` | `082450ba0789` | py:code/python/verify_lower_bounds_and_examples.py | Verified two-sided inequalities on $\mathrm{Exp}(1)-1$ across $\varepsilon \in \{0.1, 0.3, 0.7, 1.0\}$ |
| `lem:ibp_trotter` | `0e857f5bd6d8` | `b9181ea790c4` | py:code/python/verify_lower_bounds_and_examples.py | Exact IBP identity (error $6.94\times 10^{-16}$) and bounds (a)--(c) verified on $X = \mathrm{Exp}(1)-1$, $g(x)=\sin x$ |
| `lem:rotar_global_bound` | `d674c9ee3a01` | `10a332acb07d` | py:code/python/verify_symbolic.py | Verified on asymmetric $\mathrm{Exp}(1)-1$ ($0.3466 \le 1$) and heavy-tailed $t(3)/\sqrt{3}$ ($0.3007 \le 1$, infinite domain) |
| `lem:smoothing` | `c35868c8cbd2` | `1375e00a15a8` | py:code/python/verify_symbolic.py | Exact SymPy critical-point verification of $\psi_7$ norms ($35/16, 84\sqrt{5}/25<7.514, 105/2$), Gaussian $g_h$ derivative bounds, and inequalities (11)--(12) on Rademacher $W$ |
| `prop:lower_bounds` | `9d91bac2c3c1` | `acd8f7c3232f` | py:code/python/verify_lower_bounds_and_examples.py | SymPy $\mathbb{E}[f'''(X^*)]=-3\sqrt{2}/16$, Gamma(200,1) scaling, and local variance-matched Gaussian surgery $Y_r$ at $r \in \{0.1, 0.025, 0.005\}$ |
| `thm:anscombe_rotar` | `122cbb5cce69` | `cce06d46da98` | py:code/python/verify_lower_bounds_and_examples.py | Non-Feller stopping time Example 3.14 ($\nu_n = n + \mathbf{1}_{\{X_1>0\}}$, $\tau \in \{1,2\}$, KS $= 0.0071$ at $n=10$) |
| `thm:kolmogorov_wasserstein_rates` | `624a6419bdf4` | `082450ba0789` | py:code/python/verify_symbolic.py | Example 3.12 non-Feller random sums ($n=4,8,12$) satisfy $2.01(\kappa_{\nu_n}^{\mathrm{rand}})^{1/4}$; all constants ($2.01, 2.00, 2.72, 2.03$) & $h_{\mathrm{crit}}$ also checked in `verify_lower_bounds_and_examples.py` |
| `thm:trotter_rate` | `d829494b9491` | `5ae3894ef1db` | py:code/python/verify_symbolic.py | Non-Feller random sums (Example 3.12, Feller ratio $= 0.5$) converge to $\mathcal{N}(0,1)$ with $\kappa_{\nu_n}^{\mathrm{rand}} \to 0$ |
<!-- nonvacuity:end -->

## Table B — Hypothesis Ablation

<!-- ablation:start -->
| Claim | Hypothesis | Statement hash | Context hash | Verdict | Evidence | Decision | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `lem:equiv_char` | `assump:summands` | `ac6368e42bd1` | `082450ba0789` | needed | py:code/python/verify_lower_bounds_and_examples.py | — | Dropping $\mathbb{E}[X_j]=0$ ($X_j \sim \mathcal{N}(3,1)$, $m=100, \varepsilon=0.5$) violates $\kappa_m \le \varepsilon + \mathcal{R}_m(\varepsilon)$ ($1.20 > 0.545$) |
| `lem:equiv_char` | `assump:random_index` | `ac6368e42bd1` | `082450ba0789` | redundant | — | keep:standing assumption introducing Phi_j and nu_n across Section 3; independence of nu_n is only invoked in Theorems 3.5 and 3.7 | Equivalence inequalities hold for arbitrary $\mathbb{N}$-valued $\nu_n$ without independence |
| `lem:ibp_trotter` | `inline:zero-mean` | `0e857f5bd6d8` | `b9181ea790c4` | needed | py:code/python/verify_lower_bounds_and_examples.py | — | Dropping $\mathbb{E}[X]=0$ ($X \sim \mathcal{N}(1,1)$, $g=\sin$) breaks exact IBP identity (7) ($ | \text{LHS}-\text{RHS} | > 0.2$) |
| `lem:rotar_global_bound` | `assump:summands` | `d674c9ee3a01` | `10a332acb07d` | needed | py:code/python/verify_lower_bounds_and_examples.py | — | Dropping $\mathbb{E}[X]=0$ ($X \sim \mathcal{N}(5,1)$) yields $\int \|u\|\|F_X-\Phi_1\|du = 13.0 > 1 = \sigma^2$ |
| `lem:rotar_global_bound` | `assump:random_index` | `d674c9ee3a01` | `10a332acb07d` | redundant | — | keep:standing assumption introducing Phi_j and nu_n across Section 3; independence of nu_n is only invoked in Theorems 3.5 and 3.7 | Unit-interval bounds on $\mathcal{R}_{\nu_n}^{\mathrm{rand}}$ and $\kappa_{\nu_n}^{\mathrm{rand}}$ do not require independence of $\nu_n$ |
| `lem:smoothing` | `inline:L1-integrability-for-W1` | `c35868c8cbd2` | `1375e00a15a8` | needed | py:code/python/verify_symbolic.py | — | Cauchy $W$ ($\mathbb{E} | W | =\infty$) has diverging $W_1(W, X^*) = \infty$ ($\int_{-M}^M \|F_W-\Phi\|dx \sim \frac{2}{\pi}\ln M$) |
| `prop:lower_bounds` | `inline:nonzero-third-moment` | `9d91bac2c3c1` | `acd8f7c3232f` | needed | py:code/python/verify_lower_bounds_and_examples.py | — | Symmetric Rademacher ($\mathbb{E}[X_1^3]=0$) gives $d_T = O(m^{-1})$ rather than $\Omega(m^{-1/2})$ |
| `prop:lower_bounds` | `inline:finite-fourth-moment` | `9d91bac2c3c1` | `acd8f7c3232f` | redundant | — | keep:simple sufficient condition yielding an elementary O(m^{-1}) remainder in the fourth-order Taylor proof of Proposition 3.9(a) | Sharpness holds under $\mathbb{E} | X_1 | ^3<\infty$, $\mathbb{E}[X_1^3]\ne 0$, but $\mathbb{E}[X_1^4]<\infty$ keeps the proof self-contained |
| `thm:anscombe_rotar` | `assump:summands` | `122cbb5cce69` | `cce06d46da98` | needed | py:code/python/verify_lower_bounds_and_examples.py | — | Dropping independence ($X_j \equiv X_1 \sim \mathcal{N}(0,1)$) gives $\kappa_m=0$ yet $S_m/B_m = \sqrt{m}X_1$ diverges |
| `thm:anscombe_rotar` | `inline:variance-clock-stability` | `122cbb5cce69` | `cce06d46da98` | needed | py:code/python/verify_lower_bounds_and_examples.py | — | Remark 3.11 counterexample ($\nu_n = n + \mathbf{1}_{\{X_n \le 0\}}$ on Ex. 3.12): $\mathbb{E}[S_{\nu_n}/B_{\nu_n}] \to 0.0826 > 0$ |
| `thm:anscombe_rotar` | `inline:Bm-to-infinity` | `122cbb5cce69` | `cce06d46da98` | needed | py:code/python/verify_lower_bounds_and_examples.py | — | $X_j \sim \mathcal{N}(0, 2^{-j})$ gives $\kappa_m=0$ and finite $B_\infty=1$; $\nu_n = 1 + \mathbf{1}_{\{X_1 \le 0\}}$ is non-normal ($\mathbb{P}(W>0) \ne 1/2$) |
| `thm:anscombe_rotar` | `inline:kappa-m-to-zero` | `122cbb5cce69` | `cce06d46da98` | needed | py:code/python/verify_lower_bounds_and_examples.py | — | $X_j = 2^{(j-1)/2} R_j$ with $\nu_n=k_n=n$, $\tau \equiv 1$ has $\mathbb{E}[(S_n/B_n)^4] \le 2.5 < 3$, non-normal |
| `thm:anscombe_rotar` | `inline:tau-strictly-positive` | `122cbb5cce69` | `cce06d46da98` | needed | py:code/python/verify_lower_bounds_and_examples.py | — | i.i.d. $\mathcal{N}(0,1)$, $k_n=n^2$, $\nu_n = 1$ on $\{X_1>0\}$ else $n^2$ gives $\tau = \mathbf{1}_{\{X_1\le 0\}}$ and $\mathbb{P}(W>0) \to 3/4 \ne 1/2$ |
| `thm:kolmogorov_wasserstein_rates` | `assump:summands` | `624a6419bdf4` | `082450ba0789` | needed | py:code/python/verify_lower_bounds_and_examples.py | — | Dependent $X_1 = X_2 \sim \mathcal{N}(0,1)$ gives $\kappa_2 = 0$ yet $\Delta(S_2/B_2, X^*) > 0.08$ and $W_1 > 0.30$ |
| `thm:kolmogorov_wasserstein_rates` | `assump:random_index` | `624a6419bdf4` | `082450ba0789` | needed | py:code/python/verify_lower_bounds_and_examples.py | — | Dependent $\nu = 1 + \mathbf{1}_{\{X_1 \le 0\}}$ on i.i.d. $\mathcal{N}(0,1)$ gives $\kappa_\nu^{\mathrm{rand}}=0$ yet $\mathbb{E}[S_\nu/B_\nu] \approx 0.1168 > 0$ |
| `thm:trotter_rate` | `assump:summands` | `d829494b9491` | `5ae3894ef1db` | needed | py:code/python/verify_lower_bounds_and_examples.py | — | Dependent $X_1 = X_2 \sim \mathcal{N}(0,1)$ yields $\kappa_2 = 0$ yet $d_T(S_2/B_2, X^*; \cos) > 0.20$ |
| `thm:trotter_rate` | `assump:random_index` | `d829494b9491` | `5ae3894ef1db` | needed | py:code/python/verify_lower_bounds_and_examples.py | — | Dependent $\nu = 1 + \mathbf{1}_{\{X_1 \le 0\}}$ on i.i.d. $\mathcal{N}(0,1)$ yields $\kappa_\nu^{\mathrm{rand}}=0$ yet $\mathbb{E}[S_\nu/B_\nu] \approx 0.1168 > 0$ |
<!-- ablation:end -->
