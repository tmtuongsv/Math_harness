# Literature Comparison Matrix — 2026-random-rotar-trotter

| Paper | Setting | Proof Method | Hypotheses / Normalization | Metric & Rate | Gap Addressed by Present Work |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Trotter (1959) | Non-random i.i.d. / Lindeberg sums | Trotter convolution operator | $\mathbb{E}[X_j]=0$, $\mathrm{Var}(X_j) < \infty$, Lindeberg condition | Weak convergence ($C_0 / C_B^2$) | No random indices, no Rotar condition |
| Rotar (1975, 1997) | Non-random independent arrays | Characteristic functions | Non-classical Rotar condition ($\mathcal{R}_n(\varepsilon) \to 0$) | Weak convergence ($\Delta_n \to 0$) | Uses Fourier analysis; no random indices |
| Cioczek & Szynal (1987) | Non-random sums | Trotter operator | Without moment conditions | Operator convergence rates | Classical setting, not Rotar / random sums |
| Hung (2007, 2009, 2013) | Random sums in $\mathbb{R}$ and $\mathbb{R}^d$ | Trotter distance $d_T$ | Independent $N_n$, matching moments / Lindeberg | $O$ and $o$ rates in $d_T$ | Does not cover Rotar condition or Kolmogorov rates |
| Formanov et al. (2022) | Non-random sums | Characteristic functions / Stein–Tikhomirov | Parameter-free generalized Rotar characteristic | Convergence rates in $\Delta_n$ | Non-random sums only; not Trotter-operator |
| Hung (`arXiv:2307.16570`, 2023) | Random sums of double arrays | Zolotarev $\zeta_3$ (Lindeberg) & CF (Rotar) | Random Rotar condition | Qualitative $\Delta_{n,\nu_n} \to 0$ | Rotar part still uses CF; no convergence rate |
| Hung (`arXiv:2309.13988`, 2023) | Random sums of single sequence | CF (Thm 3.1) + Lindeberg–Trotter at $0$ (Thms 3.2–3.3) | Uses $1/B_{\nu_n}$ scaling & $\sum_{j=1}^n \sigma_j^2 \le M_1 < \infty$ | $O/o$ on $C_B^1(\mathbb{R})$ at $t=0$ | Contradicts $B_n \to \infty$; dimensional typo $1/B_n$; no $\Delta_{\nu_n}$ rate |
| **Present paper (2026)** | **Random sums $S_{\nu_n}/B_{\nu_n}$** | **Pure Trotter operator + IBP + smoothing** | **Correct $1/B_{\nu_n}^2$ scaling; no $\sum \sigma_j^2 \le M_1$ bound** | **Rates in $d_T$, $\Delta_{\nu_n}$, and $W_1$** | **Pure non-Fourier proof + parameter-free $\kappa_{\nu_n}^{\mathrm{rand}}$ + Kolmogorov/Wasserstein bounds** |
