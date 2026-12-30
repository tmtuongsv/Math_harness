# Future Research Directions Parked from `2026-dunkl-hardy-symmetry-breaking`

Saved on `2026-12-30` after the author chose **Direction A** for the first paper. All literature gaps below were verified via Crossref / OpenAlex / arXiv / zbMATH Open in Round 1.

---

## 1. Direct Follow-ups to Direction A (Dunkl Symmetry Breaking Series)

### Direction C (High Priority — Natural Paper 2): *Symmetry Breaking in Weighted Dunkl Hardy–Rellich and Dunkl Rellich Inequalities*
- **Gap:** Do–Lam–Lu (*J. Geom. Anal.* 2024) proved Euclidean Hardy–Rellich symmetrization ($N \ge 5$) and symmetry breaking ($N \le 4$). Tang–Chen–Shen–Jin (2022) and Lyu–Jin–Shen–Tang (2023) studied Dunkl Hardy–Rellich only with the crude Cauchy–Schwarz reflection bound $2\gamma_k$ (forcing artificial $N \ge 5 + 2\gamma_k$) and no symmetrization/symmetry-breaking analysis.
- **Core discovery from Round 1:** In $\int |\Delta_k u|^2 d\mu_k \ge C \int |x|^{-2}|\nabla_k u|^2 d\mu_k$, the weight $W(r) = r^{-2}$ has $W' < 0$, flipping the reflection defect sign to $+2\mu_\chi$ on the RHS. Mellin analysis at $n = 1, \xi = 0$ indicates **unweighted Dunkl Hardy–Rellich breaks radial symmetry in EVERY dimension $N \ge 5$** whenever $\mu_{\max,1} > \frac{d_k-5}{2} + \frac{2}{d_k^2}$ (e.g., $\mathbb{Z}_2^N$ with a single $k_1 > (N-5)/2$), shattering Euclidean $N \ge 5$ rigidity! Simultaneously, replacing $2\gamma_k$ by exact $\mu_\chi$ strictly sharpens Tang et al. (2022) & Lyu et al. (2023). For Dunkl Rellich ($\int |\Delta_k u|^2 \ge \int W|u|^2$), there is no reflection defect, suggesting the effective dimension $d_k \ge 3$ prevents symmetry breaking even in $N = 1, 2$.
- **Target venues:** *Calc. Var. PDE*, *J. Funct. Anal.*, *J. Differential Equations*, *J. Geom. Anal.*

### Direction B: *Coxeter Phase Diagrams, Quantitative Stability, and Breakdown of Markovianity for Weighted Dunkl Dirichlet Forms*
- **Core problems:**
  1. Compute the **full lower convex hull** of $\{(\mu_\chi, b(\chi)(b(\chi)+d_k-2))\}$ (full phase-transition cascade from trivial to sign representation) for classical Coxeter types $A_{N-1}, B_N, D_N, I_2(m)$ using fake degrees and Frobenius character formulas.
  2. Prove sharp **quantitative spectral-gap stability** on spherical shells $A_N(r_1, r_2)$ measuring distance to the extremizer eigenspace $\mathcal{M}_\alpha$.
  3. Characterize the exact **Beurling–Deny / Markovianity threshold** $\alpha_{\mathrm{BD}}(R, k) \le \alpha_{\mathrm{crit}}(R, k)$ of $\mathcal{E}_{\alpha,k}(u,u) = \int |x|^\alpha |\nabla_k u|^2 d\mu_k$.
- **Target venues:** *J. Funct. Anal.*, *Trans. AMS*, *J. Spectr. Theory*, *IMRN*.

### Direction D: *Improved Weighted Dunkl Hardy (Brezis–Vázquez / Logarithmic), Uncertainty Principles, and Linearized Dunkl–CKN Instability*
- **Core problems:** Extend Brezis–Vázquez & logarithmic Dunkl Hardy inequalities into the increasing-weight subcritical regime $0 < \alpha \le \alpha_{\mathrm{crit}}$; investigate symmetry breaking in weighted Dunkl Heisenberg–Pauli–Weyl uncertainty principles and Dunkl–Felli–Schneider instability for nonlinear Dunkl–CKN inequalities.
- **Target venues:** *Nonlinearity*, *Adv. Nonlinear Stud.*, *JMAA*.

---

## 2. Adjacent Ideas from Seed Papers 2 & 3 (`tmp/`)

### Idea 3 (From Gesztesy–Pang 2024/2025): *Optimal $L^p$ Power-Weighted Hardy Inequalities on Finite Intervals and Spherical Shells*
- **Note:** Gesztesy–Pang (*Bull. London Math. Soc.* 57(6), 2025, `10.1112/blms.70063`) already completed Euclidean $L^2$ Birman–Hardy–Rellich on intervals and annuli. Remaining open angles: (i) sharp **$L^p$ ($1 < p < \infty$)** power-weighted Hardy constants on $(a, b)$ and $A_N(r_1, r_2)$ via $t = \ln(x/a)$ (damped $p$-Laplacian eigenvalue problem; exact closed constant $(p-1)(\pi_p/\ln(b/a))^p$ at critical $\alpha = p - 1$ attained by $\sin_p$), and (ii) the critical $\alpha = 1$ integral-form endpoint $\frac{\pi^2}{4\ln^2(b/a)}$. (Check Gadjev `arXiv:2310.00281` carefully for $L^p$ overlap before starting.)
- **Target venues:** *JMAA*, *Proc. AMS*, *Math. Nachr.*, *Math. Inequal. Appl.*

### Idea 4 (From Anoop–Parui, MIA 2021): *Critical, Supercritical, and Weighted (CKN-Type) Improved Fractional Dunkl Hardy Inequalities*
- **Gap:** Anoop–Parui (2021) treat only subcritical $ps < d_k$ (bounded $\Omega$) and $ps < 1$ (half-space $\mathbb{R}^N_+$) with non-explicit $C(\Omega)$. Open directions: critical logarithmic fractional Dunkl Hardy ($ps = d_k$ and $ps = 1$), supercritical case ($ps > d_k$ on $\Omega\setminus\{0\}$ and $ps > 1$ on $\mathbb{R}^N_+$), and weighted fractional Dunkl CKN / explicit remainder constants.
- **Target venues:** *Potential Anal.*, *JMAA*, *Nonlinear Anal.*, *Math. Inequal. Appl.*
