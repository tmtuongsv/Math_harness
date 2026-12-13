# Paper Blueprint — `2026-meshfree-feynman-kac-darcy-uq`

## 1. Scoring Summary (Round 3)
- **Direction 2 (Péclet Local-Time Bounds & Mixed $\Gamma_D \cup \Gamma_N$ $\mathcal{O}(\Delta s)$ Feynman--Kac):**
  - Novelty: 4/5 | Technical Depth: 4/5 | Proof Feasibility: 5/5 | Python/Lean Verifiability: 5/5
- **Direction 4 (Markovian-Lifted Reflected Anomalous Transport, $H \in (1/2, 1)$, $\sigma_0 > 0$):**
  - Novelty: 5/5 | Technical Depth: 5/5 | Proof Feasibility: 4/5 | Python/Lean Verifiability: 4/5

---

## 2. Core Research Question & Verified Literature Gap
- **Research Question:** How can we construct a mathematically rigorous, mesh-free doubly stochastic Feynman--Kac solver for heterogeneous Darcy transport (Karhunen--Loève permeability) with (a) sharp non-asymptotic boundary local-time error bounds on $[0,L]$ and $\mathcal{O}(\Delta s)$ weak convergence under mixed $\Gamma_D \cup \Gamma_N$ boundaries, and (b) a Markovian-lifted $(d+dJ)$-dimensional Feynman--Kac duality for superdiffusive transport ($H \in (1/2, 1)$) that circumvents the curse of dimensionality of FEM/FDM?
- **Verified Literature Gap:**
  - *Cliffe et al. (2011)* use MLMC-FEM (spatial meshes) for stochastic Darcy.
  - *Sawhney et al. (2023)* (*Walk on Stars*) and *Bossy--Gobet--Talay (2004)* address deterministic PDEs, not doubly stochastic KL-Darcy UQ or Markovian-lifted fractional transport.

---

## 3. Candidate Main Theorems & Standing Assumptions

### Standing Assumptions (Sharpened in Round 2)
1. **Domain & Mixed Boundaries (Part A):** $D \subset \R^d$ is a bounded $C^4$ domain (or convex polyhedron with separated $\Gamma_D, \Gamma_N$) with $\overline{\Gamma_D} \cap \overline{\Gamma_N} = \emptyset$ (e.g., interior circular well $\Gamma_D$ and outer reflecting rock $\Gamma_N$).
2. **Molecular Diffusion & Fractional Regime (Part B):** $\sigma_0 > 0$ (strictly positive molecular diffusion), $H \in (1/2, 1)$, Type-II Riemann--Liouville fBM convention ($\mathbf{Z}_0 = \mathbf{0}$), and pairwise distinct decay rates $0 < \gamma_1 < \dots < \gamma_J$.
3. **Ensemble UQ:** $N_\omega \gg 1$ Karhunen--Loève realizations with $C^3_b$ (or spectral/RBF) velocity reconstruction.

### Candidate Main Theorems
- **Theorem 1 (`thm:peclet-lt-decay`):** Non-asymptotic bounds on $\Delta_{\mathrm{LT}}(x, t, \omega) = u_{(-\infty,L]} - u_{[0,L]}$: exponential decay $e^{-c\mathrm{Pe}(\omega)}$ in the interior ($x \ge \delta L$), $\mathcal{O}(\mathrm{Pe}(\omega)^{-1} e^{-2k(\omega)(T-t)})$ in the boundary layer ($x \to 0$), and sub-exponential ensemble decay $\exp(-c(\log\mathrm{Pe}_0)^2/\sigma_Y^2)$ under log-normal KL permeability.
- **Theorem 2 (`thm:weak-conv-mixed`):** Unified mixed $\Gamma_D \cup \Gamma_N$ Feynman--Kac representation and $\mathcal{O}(\Delta s)$ weak convergence coupling Gobet's mirror reflection on $\Gamma_N$ with Brownian-bridge exit detection on $\Gamma_D$.
- **Theorem 3 (`thm:volterra-skorokhod-stability`):** Pathwise $L^2$ Skorokhod stability $\mathbb{E}[\sup_{t \le T} |X_t^H - X_t^{H,(J)}|^2] \le C_T \|K_H - K_H^{(J)}\|_{L^2(0,T)}^2$ on convex polyhedral domains.
- **Theorem 4 (`thm:high-dim-fk-pde`):** $(d+dJ)$-dimensional Markovian Feynman--Kac PDE duality for the lifted system $(\bX_s^{(J)}, \mathbf{Z}_s^{(J)})$ with $\mathcal{O}(J)$ memory per path, defeating the $\mathcal{O}(N_{\mathrm{grid}}^{d+dJ})$ curse of dimensionality of FEM.

---

## 4. Preliminary Proof Strategy & Key Technical Bottlenecks
- **Part A:** Half-line Girsanov + parabolic barrier / hitting-time coupling for $\Delta_{\mathrm{LT}}$; localization of Bossy--Gobet--Talay (2004) and Gobet (2001) on separated $\Gamma_D, \Gamma_N$.
- **Part B:** Laplace representation + $L^2(0,T)$ sum-of-exponentials quadrature; convex-polyhedron Skorokhod Lipschitz continuity (bypassing semimartingale structure); polynomial-growth Tychonoff uniqueness for the $(d+dJ)$-dim PDE.

---

## 5. Toy Experiments, FEM Benchmark Design & Dead Ends to Avoid
- **FEM Comparison Experiment Design (for CAMWA):**
  - *Setup:* 2D heterogeneous Darcy domain with separated boundaries (outer reflecting rock $\Gamma_N$, interior circular monitoring/pumping well $\Gamma_D$).
  - *Experiment 1 (Localized Point Queries, $H = 1/2$):* Compare wall-clock CPU time and pointwise RMSE between Mesh-Free Feynman--Kac and a standard $P_1$-FEM solver when querying $P \in \{1, 3, 5\}$ target points across $N_\omega = 200$ KL realizations.
  - *Experiment 2 (Curse of Dimensionality, $H \in (1/2, 1)$):* Benchmark memory ($\mathcal{O}(J)$ vs. $\mathcal{O}(N_{\mathrm{grid}}^{2+2J})$) and convergence of the $(2+2J)$-dimensional Markovian lift ($J \in \{4, 8, 12\}$) where FEM is intractable.
- **Dead End 1:** Never claim $e^{-\mathrm{Pe}}$ decay at $x \to 0$ or under log-normal $\mathbb{E}_\omega[\cdot]$ (disproved by Skeptic's PDE check).
- **Dead End 2:** Never set $\sigma_0 = 0$ in the lifted Neumann PDE theorem (turns into Fichera hyperbolic boundary problem).
- **Dead End 3:** Never claim $\mathcal{O}(N\log N)$ speed over Davies--Harte FFT; frame the win as **defeating $\mathcal{O}(N_{\mathrm{grid}}^{d+dJ})$ FEM curse of dimensionality** + $\mathcal{O}(J)$ memory.

---

## 6. Promotion Settings
- **Slug:** `meshfree-feynman-kac-darcy-uq`
- **Working English Title:** `Mesh-Free Doubly Stochastic Feynman-Kac Solvers for Reflected Darcy Transport: Local-Time Bounds, Mixed Boundaries, and Markovian Lifting`
- **Target Journal / Documentclass:** *Computers and Mathematics with Applications* (CAMWA) / `article`
- **Target Lean Tier:** **Tier 3** (highest available tier in harness: zero `sorry` + `AxiomAudit.lean`) for all algebraic/deterministic cores (Duhamel/SOE identity, Péclet scaling, `lem:soe-l2-error`), and **Tier 1–2** for stochastic/PDE statements where Mathlib lacks reflected SDE & degenerate parabolic PDE infrastructure.
