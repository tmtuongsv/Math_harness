# Notation Dictionary — Sharp k-Block Phase Transitions in Wasserstein-1 and Kolmogorov Distances under the Truncated Rotar Functional

Keep all mathematical notation in `manuscript/` and `docs/` strictly synchronized with this table.

| Symbol | Meaning | Type / Space | Notes |
| :--- | :--- | :--- | :--- |
| $(\Omega, \mathcal{F}, \mathbb{P})$ | Underlying probability space | Probability space | Ambient space for all random variables |
| $\mathbb{E}[\cdot]$, $\operatorname{Var}(\cdot)$ | Expectation and variance | $L^1(\mathbb{P})$, $L^2(\mathbb{P})$ | Finite second moments only (no $L^3$ assumed) |
| $X_1, \dots, X_m$ | Independent mean-zero summands | Real-valued RVs ($m \ge 1$) | $\sigma_j^2 := \operatorname{Var}(X_j) \in (0, \infty)$ |
| $S_m$, $B_m^2$ | Partial sum and total variance | $\sum_{j=1}^m X_j$, $\sum_{j=1}^m \sigma_j^2$ | $B_m > 0$ |
| $\theta_j$, $Y_j$, $G_j$ | Normalized variance, summand, Gaussian | $\theta_j = \sigma_j^2/B_m^2$, $Y_j = X_j/B_m$, $G_j \sim \mathcal{N}(0,\theta_j)$ | $\sum_{j=1}^m \theta_j = 1$ |
| $Z$, $\Phi$, $\phi$, $\overline{\Phi}$ | Standard normal RV, CDF, density, tail | $\mathcal{N}(0,1)$ | $\overline{\Phi}(x) := 1 - \Phi(x)$ |
| $F_U$ | Distribution function of $U$ | Right-continuous $\mathbb{R} \to [0,1]$ | $F_U(x) := \mathbb{P}(U \le x)$ |
| $\Delta(U, V)$, $W_1(U, V)$ | Kolmogorov and $1$-Wasserstein distances | $\sup_x |F_U - F_V|$, $\int_{\mathbb{R}} |F_U - F_V|\,dx$ | $W_1 < \infty$ on $L^1$ |
| $w(x)$, $W(x)$ | Truncated Rotar weight and primitive | $w(x)=x^2\mathbf{1}_{\{|x|\le 1\}}+|x|\mathbf{1}_{\{|x|>1\}}$, $W(x)=\int_0^x w(t)\,dt$ | Odd, strictly increasing $W$ |
| $\kappa_1(U, V)$ | Truncated Rotar functional | $\int_{\mathbb{R}} w(x)|F_U(x) - F_V(x)|\,dx$ | $\kappa_1(X,Z) \le 1$ for standardized $X$ |
| $\tilde{\kappa}_m$ | Collective-scale Rotar functional | $\sum_{j=1}^m \kappa_1(Y_j, G_j)$ | Reduces to $\kappa_1(X_1/\sigma_1, Z)$ for $m=1$ |
| $I_1, \dots, I_k$, $\Theta_b$, $c_0$ | $k$-block partition and block variances | $\{1,\dots,m\} = \bigsqcup_{b=1}^k I_b$, $\Theta_b = \sum_{j\in I_b}\theta_j \ge c_0$ | Assumption~\ref{ass:k_block}, $c_0 \in (0, 1/k]$ |
| $U_b$, $P_b$, $\gamma_b$, $Q_b$, $q_b$, $L_b$ | Block sum, law, Gaussian law/density | $U_b = \sum_{j\in I_b} Y_j$, $Q_b = \gamma_b = \mathcal{N}(0,\Theta_b)$ | $L_b := \|q_b\|_\infty = (2\pi\Theta_b)^{-1/2}$ |
| $D_b$, $D_j$, $\kappa_b$, $\tilde{\kappa}_{m,\mathrm{blk}}$ | Block/summand CDF diff and block Rotar sum | $D_b = F_{U_b}-\Phi_{\Theta_b}$, $D_j = F_{Y_j}-\Phi_{\theta_j}$, $\kappa_b = \kappa_1(U_b,\gamma_b)$ | $\tilde{\kappa}_{m,\mathrm{blk}} := \sum_{b=1}^k \kappa_b \le 1$ |
| $R_k$, $F_{R_k}$ | $k$-fold signed remainder & its CDF | $R_k = *_{b=1}^k (P_b - Q_b)$ | $F_{R_k}(x) = R_k((-\infty, x])$ |
| $(\tilde{U}_b, \tilde{V}_b)$, $\delta_b$, $\delta_b^{\mathrm{cf}}(t)$, $\mathcal{D}_j A(x)$ | Quantile coupling, quantile diff, CF diff, $j$-th finite diff | $\delta_b = \tilde{U}_b - \tilde{V}_b$, $\delta_b^{\mathrm{cf}}(t) = \widehat{P_b}(t) - e^{-\Theta_b t^2/2}$, $F_{R_j}(x) = \mathbb{E}[\mathcal{D}_j A(x)]$ | Used in Theorem~\ref{thm:W1_kblock_phase}, Remark~\ref{rem:fourier_w1_barrier}, and Theorem~\ref{thm:subadditivity}(i) |
| $f_b$, $B_{b,*}$ | Decreasing / increasing rearrangements | $(0,1) \to [0, \infty)$ | $f_b = |\delta_b|^*$, $B_{b,*} = (w(\tilde{V}_b))_*$ |
| $T_l$, $J_l$, $L_{1,l}$ | Uniform tile, enlarged tile, local peak | $T_l = [l\delta_*,(l+1)\delta_*]$, $J_l = T_{l-1}\cup T_l\cup T_{l+1}$, $L_{1,l} = \sup_{J_l} q_1$ | Used in Theorem~\ref{thm:k2_bilinear_key} (distinct from blocks $I_b$) |
| $e_k$ | Recursive Kolmogorov exponent sequence | $e_1=1/4$, $e_2=e_3=1/2$, $e_k=(1+e_{k-3})/2$ ($k\ge 4$) | Approaches ceiling $1$ exponentially (Theorem~\ref{thm:k4_kolmogorov}) |
| $\gamma_h$, $g_h$ | Smoothing Gaussian law and density | $\gamma_h = \mathcal{N}(0, h^2)$, $g_h = q_{h^2}$ | Standard deviation $h > 0$ (Theorem~\ref{thm:k4_kolmogorov}) |
| $\Lambda_m$, $\bar{s}^2$, $\bar{s}$, $\tilde{Z}_j$ | Truncated Lyapunov sum, variance, std. RVs | $\Lambda_m = \sum \mathbb{E}[\psi(Y_j)]$, $\bar{s}^2 = \operatorname{Var}(\bar{S})$, $\tilde{Z}_j = (\bar{Y}_j - \bar{\mu}_j)/\bar{s}$ | Used in Theorem~\ref{thm:subadditivity}(ii) |
| $M_{\mathrm{blk}}$, $K_{\mathrm{Lyap}}$ | Block-size & blockwise Lyapunov-domination bounds | $\max_b |I_b| \le M_{\mathrm{blk}}$, $\sum_{j\in I_b} \theta_j^{3/2} \le K_{\mathrm{Lyap}}\sum_{j\in I_b} \kappa_1(Y_j,G_j)$ ($\forall b$) | Used in Theorem~\ref{thm:subadditivity}(iii) |
| $\zeta_{2,3}(U, V)$ | Truncated Zolotarev IPM | $\sup\{|\mathbb{E}[g(U)-g(V)]| : g \in C^3,\; \|g''\|_\infty,\|g'''\|_\infty \le 1\}$ | Satisfies exact constant-$1$ subadditivity |
| $C_{\mathrm{gc}}$, $C_{\mathrm{gc},1}$, $C_{\mathrm{gauss}}$ | Gaussian contraction constants | $C_{\mathrm{gc}} < 6.60$ ($\theta_1+\theta_2 \le 1$); $C_{\mathrm{gauss}}$ sharp sup ($\theta_1+\theta_2 = 1$) | Scale-invariant Lemma~\ref{lem:gauss_contraction}; $1.9451967 < C_{\mathrm{gauss}} < 6.60$ |
| $Y_r$ | Local variance-matched Gaussian surgery | $Z\mathbf{1}_{\{|Z|>2r\}} + \sigma_r \xi \mathbf{1}_{\{|Z|\le 2r\}}$ | $r \in (0, 1/5]$, $\kappa_1(Y_r,Z) = \Theta(r^4)$ |
| `SkewBern(q)` | Standardized skewed Bernoulli($q$) | $\sqrt{(1-q)/q}$ w.p. $q$, $-\sqrt{q/(1-q)}$ w.p. $1-q$ | Mean $0$, variance $1$ |
