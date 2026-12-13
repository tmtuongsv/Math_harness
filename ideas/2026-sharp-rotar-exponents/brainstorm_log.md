# Brainstorm Log: Sharp Non-Asymptotic Exponents and Unified Random Rotar Central Limit Theorems

- **Idea Slug:** `2026-sharp-rotar-exponents`
- **Started:** `2026-12-10`

> Record each brainstorming round, the reasoning/creative frameworks applied, key disagreements between agent roles, Python toy experiments, dead ends, and user steering decisions.

---

## Round 1 — Divergent Expansion & Literature Grounding

- **Frameworks applied:** First-Principles Assumption Audit, Mathematical SCAMPER (Invert, Substitute, Combine, Eliminate), Analogical Transfer (Bergström convolution expansion, Zolotarev $\zeta_s$ ideal metrics, Stein's method).
- **Ideator proposals:**
  1. **Direction 1 — Exact Minimax Exponents $(\alpha^*, \beta^*) = (1/4, 1/2)$ via Local Variance-Matched Surgery & Dominant-Summand Isolation:**
     - *Major breakthrough:* Removing the global variance-rescaling leakage ($c_r = 1 + \Theta(r^3)$) in Proposition 3.8(b) of `2026-random-rotar-trotter` via **local variance-matched surgery** ($Y_r$ replaces $Z$ on $\{|Z| \le 2r\}$ by $\pm \sigma_r$ with identical conditional variance and leaves $Z$ untouched on $\{|Z| > 2r\}$) yields $\kappa_1(Y_r) = \Theta(r^4)$, $\Delta(Y_r, Z) = \Theta(r) = \Theta(\kappa_1^{1/4})$, and $W_1(Y_r, Z) = \Theta(r^2) = \Theta(\kappa_1^{1/2})$.
     - *Implication:* $\alpha^* = 1/4$ is **already exact/unimprovable** in the general ($m=1$) Rotar class! Meanwhile, for $W_1$, the true minimax ceiling is $\beta^* = 1/2$, and we conjecture $W_1(S_m/B_m, Z) \le C \kappa_m^{1/2}$ (upgrading $1/3 \to 1/2$ via tail-split at $m=1$ and dominant-summand isolation / Stein / dyadic recursion for $m \ge 2$).
  2. **Direction 2 — Quantized Phase Transition in the Rotar Class ($k$-Block Exponent Ladder $\alpha^*(k) = \min(k/4, 1)$):**
     - Taking $k$ i.i.d. copies of $Y_r$ gives $\Delta(S_k/\sqrt{k}, Z) = \Omega(r^k) = \Omega(\kappa_k^{k/4})$ for $k \in \{1, 2, 3\}$ and linear $\Omega(\kappa_k)$ for $k \ge 4$.
     - Conjecture via Bergström convolution expansion: whenever $\{1, \dots, m\}$ splits into $k$ variance blocks of relative variance $\ge c_0 > 0$ (in particular, $\theta_{\max} = \max_j \sigma_j^2/B_m^2 \le 1/4 \implies k \ge 4$), $\Delta(S_m/B_m, Z) \le C(c_0)\kappa_m^{\min(k/4, 1)}$, giving **linear** $O(\kappa_m)$ even in strictly non-Feller regimes!
  3. **Direction 3 — Continuous $\zeta_s$–Rotar–Esseen Bridge & Variance-Profile Bound:**
     - Continuous family $\kappa_m^{(s)}$ for $s \in (2, 3]$ with sharp $m=1$ exponents $\Delta \asymp (\kappa^{(s)})^{1/(s+1)}$, plus a Fourier–Rotar variance-profile bound $\Delta \le C_1 \kappa_m + C_2 \theta_{\max}^\gamma \kappa_m^{1/4}$ interpolating Feller and non-Feller regimes.
  4. **Direction 4 — Quantitative Dependent-Index Variance-Clock Anscombe–Rotar Bounds & Converse Necessity / Non-Necessity:**
     - Non-asymptotic rate for Theorem 3.9 with $\tau \in \sigma(\mathcal{F}_{M_n}, \mathcal{G})$, plus quantitative Cramér–Sapogov converse for deterministic sums and a mixture non-necessity counterexample for independent random indices.
- **Literature Scout findings (verified via OpenAlex API):**
  - **Lutz Mattner (2024)**, *A convolution inequality, yielding a sharper Berry–Esseen theorem for summands Zolotarev-close to normal*, Theory Probab. Math. Statist. (`doi:10.1090/tpms/1217`): revitalizes Ul'yanov (1976) & Senatov (1998) for **i.i.d.** sums under Zolotarev $\zeta_s$ norms using a convolution inequality. **Gap:** restricted to i.i.d. (hence Feller) and untrucated $\zeta_s$; does not treat non-Feller arrays, truncated Rotar $\kappa_m$, $W_1$, or random sums.
  - **Mayya Zhilova (2020)**, *Nonclassical Berry–Esseen inequalities and accuracy of the bootstrap*, Ann. Statist. (`doi:10.1214/18-aos1802`): multivariate higher-order non-classical Berry–Esseen for sub-Gaussian vectors.
  - **Lutz Mattner & Irina Shevtsova (2019)**, *An optimal Berry–Esseen type theorem for integrals of smooth functions*, ALEA (`doi:10.30757/alea.v16-19`): optimal smooth-function bounds, not $\Delta$/$W_1$ under truncated Rotar $\kappa_m$.
  - **V. M. Zolotarev (1981, 1998)** (`doi:10.1007/bf01085920`, `doi:10.1007/bf02432348`), **Sergey G. Bobkov & Friedrich Götze (2026)** (*EJP*, `doi:10.1214/26-ejp1491`), **Christian Döbler (2015)** (`doi:10.48550/arxiv.1504.05938` — i.i.d. random sums with finite 3rd moment), **Korolev & Shevtsova (2010)** (`doi:10.1080/03461238.2010.485370`).
  - **Novelty verdict:** Direction 3 has partial overlap with classical Russian deterministic pseudomoment theory (Ul'yanov, Senatov, Zolotarev), whereas **Directions 1 & 2** (exact minimax exponents $(\alpha^*, \beta^*) = (1/4, 1/2)$ under truncated $\kappa_m$ + quantized $k$-block phase transition $\alpha^*(k) = \min(k/4, 1)$ in non-Feller / random-sum regimes) are **genuinely fresh, high-impact Q1 territory** that directly generalizes Mattner (2024)'s line of work beyond i.i.d.
- **User checkpoint decision:**
  - *Paused at end of Round 1 (2026-12-10 23:33) to resume tomorrow.*
  - **Recommended starting point for Round 2 tomorrow:** Stress-test **Direction 1 + Direction 2** combined (Skeptic Python verification of local variance-matched surgery $Y_r$ and its $k$-fold convolutions $k=1,2,3,4$; adversarial counterexample hunting on the $k$-block Bergström upper bound $\Delta \le C \kappa_m^{\min(k/4, 1)}$ and $W_1 \le C \kappa_m^{1/2}$; Proof Architect lemma tree + checking Mattner 2024 convolution inequality compatibility). Optional add-on: Direction 4 (quantitative Anscombe–Rotar + necessity).

---

## Round 2 — Dialectical Stress-Test & Toy Verification

- **Skeptic (Counterexamples & Abductive Diagnosis):**
  - **Python verification (`Y_r`, $k=1,2,3,4$):** Verified $\mathbb{E}[Y_r]=0, \operatorname{Var}(Y_r)=1$ exactly; $\Delta/\kappa_k^{k/4}$ stabilizes cleanly (`0.4669` for $k=1$, `0.7764` for $k=2$, `1.2159` for $k=3$, `2.5516` for $k=4$), and $W_1(Y_r, Z)/\kappa_1^{1/2} \approx 0.8364$. Heavy-tailed Pareto ($\alpha=2.02$) up to $m=4096$ gives no counterexample.
  - **Breakage points found:**
    1. *Combinatorial threshold:* $\theta_{\max} \le 1/4$ only guarantees **$c_0 = 1/7$** (not $1/4$, counterexample $m=7, \theta_j=1/7$).
    2. *Constant blowup & random-sum lift:* $C(c_0) = \Omega(c_0^{-3/2})$ as $c_0 \to 0$; random-sum lifting must condition on the block-good event $E_n$.
    3. *$W_1$ for $m \ge 2$:* Dominant-summand isolation and dyadic recursion both fail ($\varepsilon^{-1/4}$ blowup); must instead prove structural comparison $\kappa_1(S_m/B_m) \le C \kappa_m$.
    4. *Pure-remainder barrier:* All difficulty in Direction 2 sits in the Gaussian-free remainder $R_k = *_{b=1}^k (\nu_b - \gamma_b)$.
- **Proof Architect (Lemma Skeleton & Bottlenecks):**
  - Lemma tree: Lemmas 1.1–1.3 ($Y_r$ lower bounds), Lemma 1.4 ($m=1$ tail-split $W_1 \le 9.77\kappa_1^{1/2}$), Lemmas 2.1–2.4 ($k$-block Bergström expansion).
  - Mattner (2024) does not directly apply (restricted to i.i.d. and untruncated $\zeta_s$); must handle truncated $\kappa_m$ and non-Feller arrays.
  - Estimated Lean 4 tier: Tier 3 for Lemmas 1.1–1.3 ($Y_r$ algebra), Tier 2 for Lemma 2.3 (Bergström telescoping) & Lemma 1.4, Tier 1 for main theorems.
- **User checkpoint decision:**
  - ...

---

## Dead Ends & Lessons Learned (Do Not Repeat)

- ...
