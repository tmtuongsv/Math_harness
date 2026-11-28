# Notation Dictionary — Trotter-Operator Proof and Convergence Rates for the Random Rotar Central Limit Theorem

Keep all mathematical notation in `manuscript/` and `docs/` strictly synchronized with this table.

| Symbol | Meaning | Type / Space | Notes |
| :--- | :--- | :--- | :--- |
| $(\Omega, \mathcal{F}, \mathbb{P})$ | Underlying probability space | Measure space with $\mathbb{P}(\Omega) = 1$ | Default ambient space |
| $\mathbb{E}[\cdot]$, $\mathrm{Var}(\cdot)$ | Expectation and variance | On $L^1(\mathbb{P})$, $L^2(\mathbb{P})$ | Always verify integrability |
| $\xrightarrow{a.s.},\ \xrightarrow{p},\ \xrightarrow{d}$ | Almost sure, in probability, in distribution | Modes of convergence | State explicitly in results |
| $(X_j)_{j \ge 1}$, $F_j$, $\sigma_j^2$ | Independent r.v.s, CDF, and variance | $\mathbb{E}[X_j] = 0$, $\sigma_j^2 \in (0, \infty)$ | Not necessarily i.i.d. |
| $S_m$, $B_m^2$ | Partial sum and variance sum | $S_m = \sum_{j=1}^m X_j$, $B_m^2 = \sum_{j=1}^m \sigma_j^2$ | $B_m > 0$ and $B_m \to \infty$ |
| $(\nu_n)_{n \ge 1}$ | Random index sequence | $\mathbb{N}$-valued r.v.s, $\nu_n \xrightarrow{p} \infty$ | Independent of $(X_j), (X_j^*)$ unless noted |
| $S_{\nu_n}$, $B_{\nu_n}^2$ | Random sum and random variance sum | $\sum_{j=1}^{\nu_n} X_j$, $\sum_{j=1}^{\nu_n} \sigma_j^2$ | Normalized sum is $S_{\nu_n} / B_{\nu_n}$ |
| $X^*$, $X_j^*$, $\Phi$, $\Phi_j$ | Standard normal and $\mathcal{N}(0, \sigma_j^2)$ copies | $\Phi_j(x) = \Phi(x/\sigma_j)$ | $X^* \sim \mathcal{N}(0, 1)$ |
| $C_B(\mathbb{R})$, $C_B^r(\mathbb{R})$ | Bounded uniformly continuous functions (and $C^r$ derivatives in $C_B$) | Banach space under $\|f\|_\infty = \sup_{y \in \mathbb{R}} |f(y)|$ | $r \in \mathbb{N}$ |
| $\omega(g; \delta)$ | Modulus of continuity | $\sup_{\|u-v\|\le\delta} |g(u) - g(v)|$ | $\delta > 0$, $g \in C_B(\mathbb{R})$ |
| $T_X$ | Trotter convolution operator | $(T_X f)(y) = \mathbb{E}[f(y + X)]$ | Contraction on $C_B(\mathbb{R})$ |
| $d_T(X, Y; f)$ | Trotter distance w.r.t. $f \in C_B(\mathbb{R})$ | $\|T_X f - T_Y f\|_\infty$ | $\sup_{t \in \mathbb{R}} |\mathbb{E}[f(X+t)] - \mathbb{E}[f(Y+t)]|$ |
| $\Delta_{\nu_n}$ | Kolmogorov uniform distance | $\sup_{x \in \mathbb{R}} |\mathbb{P}(S_{\nu_n}/B_{\nu_n} \le x) - \Phi(x)|$ | Target metric for sharp CLT rates |
| $\mathcal{R}_m(\varepsilon)$, $\mathcal{R}_{\nu_n}^{\mathrm{rand}}(\varepsilon)$ | Non-random and random Rotar characteristics | $\frac{1}{B_m^2}\sum_{j=1}^m \int_{|x| > \varepsilon B_m} |x|\,|F_j(x)-\Phi_j(x)|\,dx$ | Dimensionless $1/B_m^2$ scaling |
