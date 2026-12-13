<!-- manuscript-hash: fbf68f5d6f3e548e -->
<!-- referee-stamped-at: 2026-12-13T08:21:59+00:00 -->
<!-- referee-models: A=pro,B=inherit,C=flash,Editor=pro,Blind=inherit -->
# Adversarial Referee Report — `2026-stochastic-darcy-reflected-sdes`

## Executive Summary
All five independent reviewers (Referees A, B, C, Editor, and Blind Proof Reconstruction) identify **critical, publication-blocking flaws** in `manuscript/main.tex`:
1. **`prop:darcy_1d_exact` (`eq:u_exact_1d`) is unproved and mathematically false on $[0, L]$** due to omitting the negative boundary local-time term from $dL_s^0$ at $x=0$ (violating the homogeneous Neumann BC $\partial_x u(0,t,\omega) = 0$).
2. **Pervasive boundary-condition contradiction:** Section 2 defines $\partial D = \Gamma_D \cup \Gamma_N$ with $|\Gamma_D| > 0$, yet Definition 3.1 reflects only on $\Gamma_N$ (no killing/BC on $\Gamma_D$), `thm:neumann_fk` omits any BC on $\Gamma_D$ in Eq. \eqref{eq:backward_pde}, and Sections 4.1 & 7.3 reflect on all boundaries.
3. **Missing probability & fractional SDE rigor:** Missing product probability space, filtration, measurability, Fubini--Tonelli justification, elliptic/SDE regularity, and an invalid generalized Fokker--Planck dispersion formula $D_{\mathrm{eff}}(t,H,\omega) = \frac{1}{2}\frac{d}{dt}\mathrm{Var}_{B^H}(X_t^H)$ in Section 5.1.
4. **Overclaiming & reproducibility gaps:** Single quenched realization presented under "Doubly Stochastic Ensemble Mean", unproved $\mathcal{O}(\Delta s)$ weak convergence for $H \neq 1/2$, missing simulation scripts and missing figures (`darcy_numerical_results.pdf`, `darcy_2d_heatmaps.pdf`).

---

## Major Findings

1. **[Referees A, B, Blind] False exactness claim in `prop:darcy_1d_exact` (`eq:u_exact_1d`, lines 375–383):**
   - `prop:darcy_1d_exact` has no `\begin{proof}...\end{proof}` (`proof_map.md` marks it `stated`), yet is announced in the Abstract.
   - Differentiating `eq:u_exact_1d` at $x=0$ gives $\partial_x u_{\mathrm{exact}}(0,t,\omega) = -2L e^{-(\lambda+2k(\omega))(T-t)} \neq 0$, violating the Neumann BC at $x=0$.
   - Itô's formula on $[0,L]$ yields an omitted strictly negative term $-2L e^{-\lambda(T-t)}\mathbb{E}_{\mathbf{W}}[\int_t^T e^{-2k(\omega)(T-s)}\,dL_s^0 \mid X_t=x]$. The formula holds only on the half-line $(-\infty, L]$.

2. **[Referees A, B, C] Boundary-condition contradiction across $\partial D = \Gamma_D \cup \Gamma_N$ (lines 245, 275–288, 351–372, 499):**
   - Definition 3.1 requires $\mathbf{X}_s \in \bar{D}$ a.s. while restricting reflection $L_s$ to $\Gamma_N$, with no absorption/killing on $\Gamma_D$.
   - `thm:neumann_fk` (`eq:backward_pde`) omits any boundary condition on $\Gamma_D$.

3. **[Referee A] Missing probability & regularity rigor in `thm:neumann_fk` and Sections 2–3:**
   - Missing product probability space $(\Omega \times \Omega_{\mathbf{W}}, \mathcal{F}\otimes\mathcal{F}_{\mathbf{W}}, \mathbb{P}\otimes\mathbb{P}_{\mathbf{W}})$, filtration $(\mathcal{F}_s)_{s\ge t}$, measurability, martingale integrability, continuity up to $t=T$ ($u \in C(\bar{D}\times[0,T])$), and Fubini--Tonelli justification.
   - Domain smoothness contradiction ("bounded Lipschitz domain with smooth boundary" vs. piecewise smooth / rectangular domains with corners).
   - Elliptic PDE ($f \in L^2$) does not guarantee Lipschitz $\mathbf{v}_{\mathrm{Darcy}}$; hidden source term $f_0$ needed for linear 1D velocity $b(x,\omega) = -k(\omega)(x-L)$.

4. **[Referees A, C, Editor] Unproved / invalid fractional reflected SDEs ($H \neq 1/2$) & false generalized Fokker--Planck PDE (lines 320–346, 407–428):**
   - `cheridito2003` covers only unreflected fOU; `lions1984` does not apply to non-semimartingales ($H \neq 1/2$); Euler--Maruyama with multiplicative noise for $H < 1/2$ lacks Young/rough-path justification.
   - Section 5.1 (line 346) formula $D_{\mathrm{eff}}(t,H,\omega) = \frac{1}{2}\frac{d}{dt}\mathrm{Var}_{B^H}(X_t^H)$ is false even for unreflected 1D fOU (missing $+k\,\mathrm{Var}_{B^H}(Y_t)$).
   - Algorithm 1 & Table 2 misuse Feynman--Kac notation $u^H$ for non-Markovian $H \neq 1/2$.

5. **[Referee C, Editor] Claims ledger, bibliography, & reproducibility failures:**
   - `claims_audit.py` fails (`thm:main` orphan in `sections/03_main_results.tex`; `prop:darcy_1d_exact` announced in abstract while `stated`).
   - `gobet2000` has wrong year/volume/pages (actual: *ESAIM Probab. Stat.* 5 (2001), 261–297); `berkowitz2006` flagged `weak` in `bib_verification.json`; `docs/lit_matrix.md` is empty.
   - Section 7.2 claims "Doubly Stochastic Ensemble Mean" but only evaluates a single quenched realization ($Y(\omega)=0.8$); figures and simulation scripts are missing.

---

## Minor Findings
- **m1:** `eq:fk_quenched` writes $\mathbb{E}_{\mathbf{W}}[g(\mathbf{X}_T) \mid \mathbf{X}_t=\mathbf{x}]$ for a deterministic initial condition.
- **m2:** `k`/`K` symbol collision (KL mode count $K$ vs. drift constant $K$ in Sec 4.2 vs. $k(\omega)$); undefined KL parameters $a_0, \sigma_Y, \sigma_{\log}$; overloading of $D$ and $L$.
- **m3:** Unused BibTeX entries (`giles2015`, `oksendal2003`) and missing DOIs in `references.bib`; `docs/notation.md` out of sync.
- **m4:** `Table 1` (`tab:dual_comparison`) and `Algorithm 1` (`alg:darcy_fk`) are unreferenced in prose; `m` and `n` overloaded as KL, particle, and time-step indices.

## Typos
- **T1:** Title uses `Feynman-Kac` (single hyphen) vs. `Feynman--Kac` in body.
- **T2:** Line 513 wraps a 5-line paragraph in `\textbf{\emph{...}}`.
- **T3:** BibTeX key `salamons2006` misspells `Salamon`.
- **T4:** Template comments in `main.tex` (line 5 `numbered style`, line 552 `main_detailed.tex`) mismatch content.

---

## Editor Assessment
- **Verdict:** **Reject (in current form)** for *Advances in Water Resources*.
- **Summary:** Topical fit is good, but the manuscript currently reads as an expository synthesis with an unproved/false 1D benchmark, pervasive boundary-condition contradictions, unjustified non-Markovian claims for $H \neq 1/2$, no genuine doubly stochastic ensemble UQ experiments, and missing reproducibility artifacts.

---

## Blind Reconstruction Notes (`prop:darcy_1d_exact`)
- Reconstructing `eq:u_exact_1d` from the 1D Reflected OU SDE on $[0, L]$ via Itô's formula on $e^{2ks}(X_s - L)^2$:
  - Reflection at $x=L$ ($Y_s = 0$) annihilates $2Y_s\,dL_s^L = 0$ (mirror symmetry across $x=L$ holds).
  - Reflection at $x=0$ ($Y_s = -L$) contributes $2Y_s\,dL_s^0 = -2L\,dL_s^0 \neq 0$, yielding a strictly negative omitted term $-2L e^{-\lambda(T-t)}\mathbb{E}[\int_t^T e^{-2k(T-s)}\,dL_s^0 \mid X_t=x]$.
  - Thus `eq:u_exact_1d` is exact only on $(-\infty, L]$ and is an upper bound / half-line approximation on $[0, L]$.
