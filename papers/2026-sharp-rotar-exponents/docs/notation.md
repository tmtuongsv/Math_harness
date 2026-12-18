# Notation Dictionary — Sharp Non-Asymptotic Interpolation Exponents under the Truncated Rotar Functional

Keep all mathematical notation in `manuscript/` and `docs/` strictly synchronized with this table.

| Symbol | Meaning | Type / Space | Notes |
| :--- | :--- | :--- | :--- |
| $(\Omega, \mathcal{F}, \mathbb{P})$ | Underlying probability space | Probability space | Ambient space |
| $\mathbb{E}[\cdot],\ \operatorname{Var}(\cdot)$ | Expectation and variance | Linear / quadratic functionals | Requires $L^1$ / $L^2(\mathbb{P})$ |
| $\mathcal{S}_2$ | Class of standardized real RVs ($\mathbb{E}[X]=0, \operatorname{Var}(X)=1$) | Set of RVs | Domain of Theorems 3.1--3.2 |
| $Z,\ \Phi,\ \varphi$ | Standard Gaussian $\mathcal{N}(0,1)$, its CDF, and its density | RV, $\mathbb{R}\to[0,1]$, $\mathbb{R}\to\mathbb{R}_{>0}$ | $L := \varphi(0) = (2\pi)^{-1/2}$ |
| $F_X(x)$ | Distribution function $\mathbb{P}(X \le x)$ | $\mathbb{R} \to [0,1]$ | Right-continuous, non-decreasing |
| $\Delta(X, Z),\ d_K$ | Kolmogorov distance $\sup_{x\in\mathbb{R}}\|F_X(x)-\Phi(x)\|$ | $[0, 1]$ | $d_K$ used as scalar shorthand in proofs |
| $W_1(X, Z)$ | Wasserstein-1 distance $\int_{\mathbb{R}} \|F_X(x)-\Phi(x)\|\,dx$ | $\mathbb{R}_{\ge 0}$ | Finite for $X \in \mathcal{S}_2$ |
| $w(x)$ | Weight $x^2\mathbf{1}_{\{\|x\|\le 1\}} + \|x\|\mathbf{1}_{\{\|x\|>1\}}$ | $\mathbb{R} \to \mathbb{R}_{\ge 0}$ | Kernel of $\kappa_1$ and Lemma 4.1 |
| $\kappa_1(X)$ | Truncated Rotar functional $\int_{\mathbb{R}} w(x)\|F_X(x)-\Phi(x)\|\,dx$ | $[0, 1]$ | Satisfies $\kappa_1(X) \le 1$ on $\mathcal{S}_2$ |
| $X_j,\ \sigma_j^2,\ S_m,\ B_m^2$ | Independent summands, variances, sum, total variance | RVs and $\mathbb{R}_{>0}$ | Used for $m \ge 1$ setup, Thm. 3.3, Prop. 3.4, Conj. 3.5 |
| $\theta_j,\ \theta_{\max},\ \Theta_b$ | Variance shares $\sigma_j^2/B_m^2$, maximum share, block share | $(0, 1]$ | $\sum_{j=1}^m \theta_j = 1$ |
| $\tilde{\kappa}_m$ | Collective-scale truncated Rotar functional | $\mathbb{R}_{\ge 0}$ | Cutoff at $\|u\| = \theta_j^{-1/2}$; equals $\kappa_1$ when $m=1$ |
| $Y_r,\ \sigma_r,\ p_0,\ \xi$ | Local variance-matched surgery, atom level, mass $\mathbb{P}(\|Z\|\le 2r)$, Rademacher RV | RV, $\mathbb{R}_{>0}$, $(0,1)$, $\{-1,+1\}$ | $r \in (0, 1/5]$, $\xi \perp Z$ |
| $A,\ C_{W_1}$ | Constants $A = 12^{1/3}(36\varphi(0)^3)^{1/6}$, $C_{W_1} = 1 + \frac{2}{3\sqrt{3}}A^{3/2}$ | $\mathbb{R}_{>0}$ | $A \approx 2.6276$, $C_{W_1} \approx 2.6394 < \sqrt{8}$ |
| $\lambda,\ \rho,\ \delta$ | Tail-fraction parameter, smooth-cutoff radius, sup-approximation gap | $[0,1]$, $\mathbb{R}_{>0}$, $(0, d_K)$ | Local variables in Proof of Theorem 3.1 |
| $I(x_0, a)$ | $\int_0^a (a-t)\,w(x_0+t)\,dt$ | $\mathbb{R}_{\ge 0}$ | Lemma 4.1 |
| $a,\ a_\delta$ | $d_K/L$ and $(d_K-\delta)/L$ | $(0, 3/2)$ | Proof of Theorem 3.1, Step 1 |
| $c,\ u,\ v,\ s$ | Local parameters in Lemma 4.1 ($c=-x_0/a$; $u=-1-x_0$, $v=a-u$; $s=1-x_0$) | $\mathbb{R}$ | Lemma 4.1 only |
| $J_C,\ J_D$ | Lower-bound integrals in Cases 3 and 4 of Lemma 4.1 | $\mathbb{R}_{\ge 0}$ | Lemma 4.1 only |
| $\eta$ | Level in the minimax statement | $(0, 1]$ | Theorem 3.2 |
| $c_1,\dots,c_4$ | Universal constants of Theorem 3.2 | $\mathbb{R}_{>0}$ | $c_1=\varphi_*/5$, $c_2=(36\varphi(0)^3)^{1/4}$, $c_3=\varphi_*^2/(75\varphi(0))$, $c_4=C_{W_1}$ |
| $C_\kappa,\ \varphi_*$ | $\frac{64}{3}\varphi(0)$ and $\varphi(2/5)$ | $\mathbb{R}_{>0}$ | Uniform bounds on $(0, 1/5]$, Proof of Theorem 3.2 |
| $C_0,\ C_*(k, c_0)$ | Comparison constant (Remark 3.2); conjecture constant | $\mathbb{R}_{>0}$ | Remark 3.2; Conjecture 3.5 |
| $c_0,\ k$ | Block-share lower bound; number of blocks | $(0,1/k]$, $\mathbb{N}$ | Assumption (A) |
| $\nu_s$ | Difference pseudomoment $\int_{\mathbb{R}} \|x\|^{s-1}\|F_X(x)-\Phi(x)\|\,dx$ | $\mathbb{R}_{\ge 0}$ | Remark on $\nu_2$ |
| $Y_j,\ \Phi_{\theta_j},\ D_j$ | Scaled summand $X_j/B_m$, $\mathcal{N}(0,\theta_j)$ CDF, discrepancy $F_{Y_j}-\Phi_{\theta_j}$ | RV, $\mathbb{R}\to[0,1]$, $\mathbb{R}\to[-1,1]$ | Proof of Theorem 3.3 |
| $\tilde{\kappa}_{m,j},\ \tilde{\kappa}_{m,b}$ | Summand and block contributions to $\tilde{\kappa}_m$ | $\mathbb{R}_{\ge 0}$ | $\sum_j \tilde{\kappa}_{m,j} = \sum_b \tilde{\kappa}_{m,b} = \tilde{\kappa}_m$ |
| $U_b,\ \varphi_{U_b},\ \delta_b(t)$ | Block sum $\sum_{j\in I_b} Y_j$, its CF, and $\varphi_{U_b}(t)-e^{-\Theta_b t^2/2}$ | RV, $\mathbb{R}\to\mathbb{C}$ | Proof of Theorem 3.3 |
| $C_1,\ C(k, c_0)$ | Explicit constants in Theorem 3.3 | $\mathbb{R}_{>0}$ | $C_1 = \frac{7}{3\pi} + \frac{24}{\pi\sqrt{2\pi}} \approx 3.7904$; $C(1, c_0) = C_1$ |
| $c_R,\ F_R$ | Rademacher constant $\int u^2\|F_R-\Phi\|\,du \approx 0.558$ and Rademacher CDF | $\mathbb{R}_{>0}$, $\mathbb{R}\to[0,1]$ | Proposition 3.4 and Remark 3.2 |
| $E,\ x^*$ | All-atomic event $\bigcap_{b=1}^k\{\|Z_b\|\le 2r\}$ and mode jump point $\sigma_r j/\sqrt{k}$ | Event, $\mathbb{R}$ | Proof of Proposition 3.4 |
