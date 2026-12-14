# Literature Matrix — Sharp Non-Asymptotic Interpolation Exponents under the Truncated Rotar Functional

Every row corresponds to a verified entry in `literature/references.bib`.

| BibTeX Key | Venue / Year | Setting & Assumptions | Main Bound / Theorem | Proof Technique | Gap / Relevance |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `esseen1945` | Acta Math. 77, 1945 | General 1D distribution function $F$ vs. smooth $G$ ($|G'| \le M$) | Esseen's smoothing inequality $\Delta(F, G) \le \frac{1}{\pi}\int_{-T}^T \frac{|\varphi_F(t)-\varphi_G(t)|}{|t|}\,dt + \frac{24 M}{\pi T}$ | Fourier / Fej\'er-type smoothing kernel | Used directly in Proof of Theorem~\ref{thm:k_block_es} with $G = \Phi$, $M = (2\pi)^{-1/2}$ |
| `rotar1978` | Theory Probab. Appl. 22(4), 1978 | Independent non-Feller summands without finite third moments | Non-classical CLT rates via truncated difference pseudomoments | Smoothing + truncated pseudomoment decomposition | Origin of truncated Rotar functionals; does not isolate exact single-variable $(\Delta, W_1, \kappa_1)$ minimax exponents |
| `zolotarev1997` | De Gruyter, 1997 | General summation of independent RVs under ideal metrics $\zeta_s$ | Systematic theory of probability metrics and pseudomoments | Ideal metric regularity and smoothing | Foundational framework for $\zeta_s$ and difference pseudomoments |
| `ross2011` | Probab. Surv. 8, 2011 | General normal approximation via Stein's method | Classical smoothing bound $d_K(X, Z) \le \sqrt{2\|\varphi\|_\infty W_1(X, Z)}$ | Monotonicity of $F_X$ + Lipschitzness of $\Phi$ | Background comparison; our Theorem~\ref{thm:w1_upper} extends monotonicity smoothing to the $x^2$-weighted functional $\kappa_1$ |
| `mattner2024` | Theory Probab. Math. Statist., 2024 | i.i.d. sums with Zolotarev-close summands ($\zeta_1, \zeta_3$) | Sharper Berry--Esseen constants for i.i.d. sums | Convolution inequality | Related pseudomoment CLT rate for i.i.d. sums; complementary to our $m=1$ interpolation exponents under $\kappa_1$ |
| `bobkov2026` | Electron. J. Probab., 2026 | Multivariate $\mathbb{R}^d$ Zolotarev distances | Quantitative Cram\'er--Wold theorem bounding $\mathbb{R}^d$ metrics via 1D projections | Fourier / spherical harmonic analysis | Background on Zolotarev metrics in high dimensions |
| `zhilova2020` | Ann. Statist. 48(4), 2020 | High-dimensional independent sub-Gaussian vectors | Nonclassical Berry--Esseen bounds over Euclidean balls & bootstrap accuracy | Higher-order moment matching + Gaussian comparison | Background on nonclassical Berry--Esseen bounds in a distinct sub-Gaussian regime |

Every BibTeX entry must pass `~/.venv/bin/python shared/scripts/verify_bib.py --paper <slug>` (Crossref / arXiv / zbMATH Open); results are cached in `literature/bib_verification.json`.

## Attribution ledger (theorem-level citations)

Checked by `shared/scripts/attribution_audit.py`. One row per external result cited with a locator (`\cite[Thm~X]{key}`, `Theorem~X in~\cite{key}`, ...).

<!-- attribution-ledger:start -->
| Cite key | Locator | Exact statement (page) | Use | Hypotheses checked in our setting | Used in |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `ross2011` | Prop. 1.2(2) | If $Z$ has Lebesgue density bounded by $C$, then $d_K(W, Z) \le \sqrt{2 C\, d_W(W, Z)}$ (Probab. Surv. 8, 2011, pp. 210--293) | comparison | $Z = \mathcal{N}(0, 1)$, $C = \varphi(0) = (2\pi)^{-1/2}$; $W$ any real-valued RV | Section 1 (Introduction); Remark on $\nu_2$ |
| `esseen1945` | Ch. II, Thm. 2a | For any CDF $F$ and differentiable $G$ with $\sup_x \|G'(x)\| \le M$ and $F(-\infty)=G(-\infty)=0, F(\infty)=G(\infty)=1$, $\sup_x \|F(x)-G(x)\| \le \frac{1}{\pi}\int_{-T}^T \frac{\|\varphi_F(t)-\varphi_G(t)\|}{\|t\|}\,dt + \frac{24 M}{\pi T}$ for all $T > 0$ (Acta Math. 77, 1945, p. 32) | used | $F = F_{S_m/B_m}$ is a proper CDF; $G = \Phi$ is $C^1$ with $\sup_x \|\Phi'(x)\| = \varphi(0) = (2\pi)^{-1/2} =: M$; $T > 0$ chosen explicitly | Proof of Theorem~\ref{thm:k_block_es} |
<!-- attribution-ledger:end -->
