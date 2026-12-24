# Literature Comparison Matrix — 2026-random-rotar-trotter

| Paper | Setting | Proof Method | Hypotheses / Normalization | Metric & Rate | Gap Addressed by Present Work |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Trotter (1959) | Non-random i.i.d. / Lindeberg sums | Trotter convolution operator | $\mathbb{E}[X_j]=0$, $\mathrm{Var}(X_j) < \infty$, Lindeberg condition | Weak convergence ($C_0 / C_B^2$) | No random indices, no Rotar condition |
| Rotar (1975, 1997) | Non-random independent arrays | Characteristic functions | Non-classical Rotar condition ($\mathcal{R}_n(\varepsilon) \to 0$) | Weak convergence ($\Delta_n \to 0$) | Uses Fourier analysis; no random indices |
| Cioczek & Szynal (1987) | Non-random sums | Trotter operator | Without moment conditions | Operator convergence rates | Classical setting, not Rotar / random sums |
| Hung (2007, 2009, 2013) | Random sums in $\mathbb{R}$ and $\mathbb{R}^d$ | Trotter distance $d_T$ | Independent $N_n$, matching moments / Lindeberg | $O$ and $o$ rates in $d_T$ | Does not cover Rotar condition or Kolmogorov rates |
| Formanov (2002); Formanov et al. (2022) | Non-random sums | Characteristic functions / Stein–Tikhomirov | Parameter-free generalized Rotar characteristic | Convergence rates in $\Delta_n$ | Non-random sums only; not Trotter-operator |
| Hung (`arXiv:2307.16570`, 2023) | Random sums of double arrays | Zolotarev $\zeta_3$ (Lindeberg) & CF (Rotar) | Random Rotar condition | Qualitative $\Delta_{n,\nu_n} \to 0$ | Rotar part still uses CF; no convergence rate |
| Hung (`arXiv:2309.13988`, 2023) | Random sums of single sequence | CF (Thm 3.1) + Lindeberg–Trotter at $0$ (Thms 3.2–3.3) | Uses $1/B_{\nu_n}$ scaling & $\sum_{j=1}^n \sigma_j^2 \le M_1 < \infty$ | $O/o$ on $C_B^1(\mathbb{R})$ at $t=0$ | Contradicts $B_n \to \infty$; dimensional typo $1/B_n$; no $\Delta_{\nu_n}$ rate |
| Tuong (`arXiv:2612.31053`, 2026) | Single variable & deterministic $k$-block sums | Monotonicity, smooth truncation, local surgery | Truncated Rotar functional $\kappa_1$ / $\tilde{\kappa}_m$ | Exact single-variable $(1/4, 1/2)$ & $k$-block exponents | Companion paper on deterministic interpolation exponents; no Trotter operator, random sums, Anscombe transfer, or full Lean 4 proof |
| **Present paper (2026)** | **Random sums $S_{\nu_n}/B_{\nu_n}$** | **Pure Trotter operator + IBP + smoothing** | **Correct $1/B_{\nu_n}^2$ scaling; no $\sum \sigma_j^2 \le M_1$ bound** | **Rates in $d_T$, $\Delta_{\nu_n}$, and $W_1$ + Anscombe transfer** | **Pure non-Fourier proof + parameter-free $\kappa_{\nu_n}^{\mathrm{rand}}$ + explicit Kolmogorov/Wasserstein bounds + Lean 4 Tier 3** |

## Attribution ledger (theorem-level citations)

Checked by `shared/scripts/attribution_audit.py`. One row per external result cited with a locator (`\cite[Thm~X]{key}`, `Theorem~X in~\cite{key}`, ...). `Use`: `used` (invoked in our proofs; hypotheses check mandatory), `comparison` (we compare with / improve on it; exact statement mandatory), `background` (pointer only).

<!-- attribution-ledger:start -->
| Cite key | Locator | Exact statement (page) | Use | Hypotheses checked in our setting | Used in |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `hung2023rotar` | Thm 3.1 | "(Random Rotar CLT) For every ε > 0: (i) a sequence obeys the random Rotar CLT (8) if the random Rotar condition (13) holds; (ii) under the random Feller condition (12), (8) implies (13)." Proof of (i) via the characteristic-function inequality (16). (arXiv:2309.13988v1, p. 8) | comparison | — | sec:intro |
| `hung2023rotar` | Thm 3.2--3.3 | Thm 3.2: under Σ_{j≤n}(E\|X_j\| + E\|X_j^*\| + 2σ_j²) ≤ M_1 < ∞ (19), for f ∈ C_B^1: \|E f(S_{ν_n}/B_{ν_n}) − E f(X^*)\| ≤ M_1 E{B_{ν_n}^{-1} ω(f′; B_{ν_n}^{-1})} (20), and O(E B_{ν_n}^{-(1+α)}) for f′ ∈ Lip(α). Thm 3.3: under Σ_{j≤n}(E\|X_j\| + E\|X_j^*\|) ≤ M_2 < ∞ (26) and the random Rotar condition (14), the difference is o(E B_{ν_n}^{-1}). (pp. 9, 11) | comparison | — | sec:intro |
| `hung2023classical` | Thm 5.1 | Random Lindeberg CLT for independent double arrays proved via Zolotarev's ideal metric $\zeta_3$ (arXiv:2307.16570v1, Section 5). | comparison | — | sec:intro |
| `hung2023classical` | Thm 5.4 | "(Random Rotar's theorem) For every ε > 0: (A) (RR) ⇒ (RCLT); (B) (RF) & (RCLT) ⇒ (RR)." Proof of (A) via the characteristic-function inequality (21) taken from Rotar (1975), Thm 1, formula (6). (arXiv:2307.16570v1, pp. 18–19) | comparison | — | sec:intro |
| `shiryaev1996probability` | Ch. III, §4, Thm 1 | Textbook statement of Rotar's (non-random) CLT; cited as "see also" next to Rotar (1975, 1997). Not checked against the book. | background | — | sec:intro |
| `gut2009stopped` | Ch. I | Survey of Anscombe / Rényi–Guiaşu random-index limit theorems; cited as "see also". Not checked against the book. | background | — | sec:main |
<!-- attribution-ledger:end -->
