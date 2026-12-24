# Notation Dictionary — Trotter-Operator Proof and Convergence Rates for the Random Rotar Central Limit Theorem

Keep all mathematical notation in `manuscript/` and `docs/` strictly synchronized with this table.

| Symbol | Meaning | Type / Space | Notes |
| :--- | :--- | :--- | :--- |
| $(\Omega, \mathcal{F}, \mathbb{P})$ | Underlying probability space | Measure space with $\mathbb{P}(\Omega) = 1$ | Default ambient space |
| $\mathbb{E}[\cdot]$, $\mathrm{Var}(\cdot)$ | Expectation and variance | On $L^1(\mathbb{P})$, $L^2(\mathbb{P})$ | Always verify integrability |
| $\xrightarrow{a.s.},\ \xrightarrow{p},\ \xrightarrow{d}$ | Almost sure, in probability, in distribution | Modes of convergence | State explicitly in results |
| $(X_j)_{j \ge 1}$, $F_j$, $\sigma_j^2$ | Independent r.v.s, CDF, and variance | $\mathbb{E}[X_j] = 0$, $\sigma_j^2 \in (0, \infty)$ | Not necessarily i.i.d. |
| $S_m$, $B_m^2$ | Partial sum and variance sum | $S_m = \sum_{j=1}^m X_j$, $B_m^2 = \sum_{j=1}^m \sigma_j^2$ | $B_m > 0$ ($B_m \to \infty$ only for asymptotic transfers) |
| $(\nu_n)_{n \ge 1}$ | Random index sequence | $\mathbb{N}$-valued r.v.s | Independent of $(X_j)$ in Thms 3.5 & 3.7; dependent in Thm 3.10 |
| $S_{\nu_n}$, $B_{\nu_n}^2$ | Random sum and random variance sum | $\sum_{j=1}^{\nu_n} X_j$, $\sum_{j=1}^{\nu_n} \sigma_j^2$ | Normalized sum is $S_{\nu_n} / B_{\nu_n}$ |
| $X^*$, $X_j^*$, $\Phi$, $\Phi_j$ | Standard normal and $\mathcal{N}(0, \sigma_j^2)$ copies | $\Phi_j(x) = \Phi(x/\sigma_j)$ | $X^* \sim \mathcal{N}(0, 1)$, density $\phi$ |
| $C_B(\mathbb{R})$, $C_B^r(\mathbb{R})$ | Bounded uniformly continuous functions (and $C^r$ derivatives in $C_B$) | Banach space under $\|f\|_\infty = \sup_{y \in \mathbb{R}} |f(y)|$ | $r \in \mathbb{N}$ |
| $\omega(g; \delta)$ | Modulus of continuity | $\sup_{\lvert u-v\rvert\le\delta} \lvert g(u) - g(v)\rvert$ | $\delta > 0$, $g \in C_B(\mathbb{R})$ |
| $T_X$ | Trotter convolution operator | $(T_X f)(y) = \mathbb{E}[f(y + X)]$ | Contraction on $C_B(\mathbb{R})$ |
| $d_T(X, Y; f)$ | Trotter distance w.r.t. $f \in C_B(\mathbb{R})$ | $\|T_X f - T_Y f\|_\infty$ | $\sup_{t \in \mathbb{R}} |\mathbb{E}[f(X+t)] - \mathbb{E}[f(Y+t)]|$ |
| $\Delta(W, X^*)$, $\Delta_{\nu_n}$ | Kolmogorov uniform distance | $\sup_{x \in \mathbb{R}} |\mathbb{P}(W \le x) - \Phi(x)|$ | $\Delta_{\nu_n} := \Delta(S_{\nu_n}/B_{\nu_n}, X^*)$ |
| $W_1(W, X^*)$ | $1$-Wasserstein (Kantorovich--Rubinstein) distance | $\sup_{g \in \mathrm{Lip}(1)} |\mathbb{E}[g(W)] - \mathbb{E}[g(X^*)]|$ | Defined when $\mathbb{E}|W| < \infty$ |
| $\mathcal{R}_m(\varepsilon)$, $\mathcal{R}_{\nu_n}^{\mathrm{rand}}(\varepsilon)$ | Truncated deterministic and random Rotar characteristics | $\frac{1}{B_m^2}\sum_{j=1}^m \int_{\lvert u\rvert > \varepsilon B_m} \lvert u\rvert\,\lvert F_j(u)-\Phi_j(u)\rvert\,du$ | Dimensionless $1/B_m^2$ scaling |
| $\mathcal{R}_m^{\mathrm{sum}}(\varepsilon)$, $L_m(\varepsilon)$, $L_m^*(\varepsilon)$ | Tail-sum replacement and Lindeberg functionals | Proposition 3.2 (`prop:proximity_separation`) | Used to quantify separation from Lindeberg--Feller |
| $\kappa_m$, $\kappa_{\nu_n}^{\mathrm{rand}}$ | Parameter-free Rotar characteristics | $\frac{1}{B_m^2}\sum_{j=1}^m \int_{\mathbb{R}} \lvert u\rvert\min(\lvert u\rvert/B_m, 1)\lvert F_j(u)-\Phi_j(u)\rvert\,du$ | $\kappa_{\nu_n}^{\mathrm{rand}} = \mathbb{E}[\kappa_{\nu_n}] \in [0, 1]$ |
| $\rho_j^*$, $\Lambda_m$, $\Lambda_{\nu_n}^{\mathrm{rand}}$ | Third-order Rotar pseudomoment and deterministic/random ratios | $\rho_j^* = \int_{\mathbb{R}} u^2 \lvert F_j(u)-\Phi_j(u)\rvert\,du$, $\Lambda_m = B_m^{-3}\sum_{j=1}^m\rho_j^*$, $\Lambda_{\nu_n}^{\mathrm{rand}} = \mathbb{E}[\Lambda_{\nu_n}]$ | Sharp rate quantity on $C_B^3(\mathbb{R})$ |
| $\psi_7$, $g_h$ | Degree-$7$ $C_B^3(\mathbb{R})$ cutoff and Gaussian convolution | $g_h(y) = \mathbb{E}[g(y + h X^*)]$ | Smoothing kernels in Lemma 3.6 |
| $\mathcal{F}_m$, $\mathcal{F}_\infty$, $\tau$ | Natural filtration and variance-clock limit | $\mathcal{F}_m = \sigma(X_1,\dots,X_m)$, $B_{\nu_n}^2/B_{k_n}^2 \xrightarrow{p} \tau > 0$ | Dependent-index Anscombe transfer (Thm 3.10) |
| $\mathbf{1}_A$ (`\ind`) | Indicator function of event or set $A$ | $\Omega \to \{0, 1\}$ or $\mathbb{R} \to \{0, 1\}$ | Used in truncations, random sums, and stopping times |
