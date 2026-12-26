<!-- manuscript-hash: f3315697155f7dbd -->
<!-- referee-stamped-at: 2026-12-26T16:28:04+00:00 -->
<!-- referee-models: A=gpt-6+claude-sonnet-5-6+grok-4+gemini-neon,B=claude-sonnet-5-6+gpt-6+gemini-neon,C=gpt-6+claude-sonnet-5-6+grok-4,Editor=claude-sonnet-5-6+gpt-6+grok-4+gemini-neon,Blind=claude-sonnet-5-6+gpt-6+grok-4.5+gemini-neon -->
<!-- referee-claims: {"lem:W_lower_bound": "4bbdd25511b0", "lem:gauss_contraction": "ebd243b5b4f8", "lem:one_sided_lip": "ec3161475ccd", "lem:proper_subsets": "277be78cda0c", "prop:kolmogorov_lower": "508b4c7b93f7", "prop:lattice_nogo": "00b9d3f877ae", "prop:mattner_baseline": "7e70b8b70551", "thm:W1_kblock_phase": "5049f342ea97", "thm:k2_bilinear_key": "c895b01e40bd", "thm:k4_kolmogorov": "5e1f664406bd", "thm:subadditivity": "6c8d4019084f"} -->
# Adversarial Referee Report — Round 1 (Internal) & Round 2 (Multi-Family External)

**Paper:** *Sharp $k$-Block Phase Transitions in Wasserstein-$1$ and Improved Kolmogorov Bounds under the Truncated Rotar Functional* (`papers/2026-rotar-kblock-phase-transition`)  
**Review Rounds:**
- **Round 1 (2026-12-23, Internal — Gemini family):** 5 isolated subagents (`gemini-neon`: Referee A, Referee B, Editor, Blind Prover, Blind Lean Back-Translator).
- **Round 2 (2026-12-26, External Multi-Family — Claude, OpenAI/GPT, Grok):** 6 independent external files (3 Full Reviews + 3 Blind Reconstructions) archived in `docs/referee_pack/` and imported via `referee_pack.py --import` into `docs/referee_events.jsonl` and `docs/referee_raw/external_round2_import.md`:
  - **Claude (`claude-sonnet-5-6`):** `phan_bien_2026-rotar-kblock-phase-transition.md` (Full) & `blink phan_bien_rotar_kblock.md` (Blind).
  - **OpenAI (`gpt-6`):** `referee_report_rotar_kblock.md` (Full) & `blink referee_report_rotar_kblock.md` (Blind).
  - **Grok (`grok-4` / `Grok-4.5`):** `referee_report_2026-rotar-kblock-phase-transition.md` (Full) & `blind_reconstruction_critique_2026-rotar-kblock.md` (Blind).

---

## Overall Verdict

**Accept (subject to human author read-through `H1` and novelty signoff).** Across four independent model families (Gemini, Claude, OpenAI/GPT, Grok — 11 total full and blind reviews), no mathematical counterexample was found to any main theorem; every logical gap, sign/direction error, rounding error, literature omission, notation drift, and proof-auditability request raised in Round 1 (M1–M6) and Round 2 (R2-M1 through R2-M10) has been resolved and re-verified cleanly across LaTeX, BibTeX, Python, and Lean 4.

---

## Editor Assessment

- **Consensus Strengths:** All four model families confirmed that the sharp-exponent $W_1$ $k$-block phase transition $\min((k+1)/4, 1)$ with early linear saturation at $k = 3$ (Theorem~\ref{thm:W1_kblock_phase}) and the unconditional two-summand subadditivity without $\theta_{\min}$ bounds plus the $C_{\mathrm{gauss}} > 1.9451967$ lower bound (Theorem~\ref{thm:subadditivity}) are genuine, non-trivial contributions that do not follow by rescaling from Mattner (2024) or classical Lyapunov/ideal-metric bounds.
- **Positioning & Transparency Fixes Applied in Round 2:**
  1. Cited our companion paper `tran2026sharp` explicitly in the Introduction and Setup, clearly delimiting prior work ($k = 1$ exponents, $Y_r$ surgery, Esseen $k/(3k+1)$ bound, and `conj:k_block_phase`) from the new contributions here (Claude M1).
  2. Made the **block-level ($\tilde{\kappa}_{m,\mathrm{blk}}$) vs. summand-level ($\tilde{\kappa}_m$)** distinction explicit in the Abstract, Introduction, Setup, and Theorem statements, clarifying that Theorems~\ref{thm:W1_kblock_phase},~\ref{thm:k2_bilinear_key}, and~\ref{thm:k4_kolmogorov} are intrinsically statements about $k$ independent block sums, while lifting to $\tilde{\kappa}_m$ holds in the three regimes of Theorem~\ref{thm:subadditivity}(iii) and remains open in general (Claude M4, GPT Editor/Blind).
  3. Corrected Stein-method literature comparison by citing Goldstein \cite{goldstein2010} (zero-bias $L^1$ bounds vanish on Gaussians without blocks but require finite third moments / zero-bias distance, whereas our bounds need only finite second moments) and softened the bilinear $W_1$ stochastic-ordering comparison to an explicit open question (Claude M3).
  4. Removed "Breakthrough" from Theorem~\ref{thm:k4_kolmogorov} and "Complete" overclaiming from Theorem~\ref{thm:W1_kblock_phase}; clearly labeled Proposition~\ref{prop:mattner_baseline} as a baseline (noting it also follows directly from Theorem~\ref{thm:k2_bilinear_key} + Lemma~\ref{lem:proper_subsets}).
  5. Clarified Lean 4 verification scope transparently in `main.tex` (AI Disclosure) and `docs/proof_map.md`: `CoreLemmas.lean` checks only seven auxiliary deterministic weight/algebraic lemmas without `sorry`, and does **not** formalize the probabilistic proofs of the main theorems (GPT M6, Claude m14, Blind GPT/Claude).
- **Venue Fit:** *Theory of Probability and Mathematical Statistics (TPMS)* or *Journal of Theoretical Probability (JTP)* (with *Bernoulli* as an ambitious target).

---

## Major Issues

All 7 consolidated Round 2 external issues (`R2-M1`–`R2-M7`, spanning Claude, GPT, and Grok) and all 6 Round 1 internal issues (`M1`–`M6`, Gemini) have been resolved and verified cleanly below.

**Round 2 (External Multi-Family: Claude, GPT, Grok) — All Resolved:**

1. **`R2-M1` (Companion paper citation — Claude M1):** `tran2026sharp` (*Sharp Non-Asymptotic Interpolation Exponents under the Truncated Rotar Functional*) was omitted from the Introduction and bibliography.
   - **Resolution:** Added `@misc{tran2026sharp}` (verified directly against local companion manuscript `papers/2026-sharp-rotar-exponents/manuscript/main.tex`) and an explicit delimitation paragraph in `01_intro.tex`.
2. **`R2-M2` (Unproved Kolmogorov lower-bound ceiling — Claude M2):** Table 1 and Discussion used the ceiling $\min(k/4, 1)$ ($1/4$ sharp at $k=1$, $3/4$ at $k=3$, $1$ at $k=4$), but only $k=2$ was proved in the text.
   - **Resolution:** Added and proved Proposition~\ref{prop:kolmogorov_lower} (`prop:kolmogorov_lower`) establishing $\Delta(S_k/\sqrt{k}, Z) = \Omega(r^k) = \Omega(\tilde{\kappa}_{k,\mathrm{blk}}^{k/4})$ for all $k \ge 1$ on $Y_r^{\otimes k}$ and $\gamma \le 1$ via i.i.d.\ Rademacher arrays.
3. **`R2-M3` (Literature comparisons: zero-bias Stein & bilinear $W_1$ — Claude M3, m6):** Overstated that all Stein bounds fail to vanish on Gaussians, and overstated that `prop:lattice_nogo` rules out unconditional $\sqrt{W_1(1)W_1(2)}$.
   - **Resolution:** Added verified citation `goldstein2010` (`doi:10.1214/10-aop527`) clarifying that zero-bias $L^1$ bounds vanish on Gaussians but require third moments / zero-bias distance, whereas our bounds need only $L^2$; stated Mattner \cite[Lem.~4.5]{mattner2024} accurately and reframed unconditional pure-$W_1$ geometric-mean bounds as open; added explicit counterexample showing $(\kappa_1\kappa_2)^{1/4}$ cannot be strengthened to $\min(\kappa_1,\kappa_2)^{1/2}$.
4. **`R2-M4` (Reversed inequality direction, rounding error, and Sheppard sign — Claude m1–m4, Blind Claude E1–E3, Grok T3):**
   - `01_intro.tex` and `rem:fourier_w1_barrier` wrote $\kappa^{k/(3k+1)} < \kappa^{1/3}$ and $\kappa^{2k/(6k+1)} < \kappa^{1/3}$ (reversed for $\kappa \in (0,1)$); fixed to compare exponents $\frac{k}{3k+1} < \frac{1}{3}$ and $\frac{2k}{6k+1} < \frac{1}{3}$, softened "cannot be replicated" to "not captured by the standard $L^2$-Plancherel scheme", and unified notation $\kappa_b$.
   - Abstract/Intro/Notation wrote $C_0 \ge 1.945197$ whereas the exact value is $1.94519673139\ldots < 1.945197$; unified everywhere to $> 1.9451967$ and certified in `verify_core_lemmas.py`.
   - `prop:lattice_nogo` proof had wrong Sheppard sign ($+h^2/12$ instead of $-h^2/12$) and cited `prop:mattner_baseline` (which gives $O(h^{1/2})$ on the lattice) for $\|F_{R_k}\|_\infty = O(h)$; corrected sign to $\sigma_h^2 = 1/k - h^2/12 + O(h^4)$ (verified numerically in `verify_core_lemmas.py`), replaced the upper bound with $\|D_b\|_\infty = O(h)$ + Young's inequality $\|F_{R_k}\|_\infty \le 2^{k-1}\|D_1\|_\infty = O(h)$, and clarified the method-level scope of `prop:lattice_nogo`.
5. **`R2-M5` (Self-contained Reverse Hardy–Littlewood & canonical coupling space — GPT M5, Claude m8):** `lieb2001` Ch.~3 does not explicitly state the reverse form; canonical product space and measurability of rearrangements were compressed.
   - **Resolution:** Constructed independent quantile couplings $(\tilde{U}_b, \tilde{V}_b)$ explicitly on $((0,1)^k, \mathcal{B}((0,1)^k), \mathrm{Leb}^{\otimes k})$, proved Reverse Hardy–Littlewood self-containedly in 4 lines via Tonelli + Fr\'echet--Hoeffding, changed `lieb2001` attribution to `background`, and renamed the layer-cake exponent from $k$ to $r$.
6. **`R2-M6` (Auditability of Bikelis truncation, rescaling, outer tiles, lower bound, and DCT — GPT M1, M2, M3, M4, M7; Grok m1, m2):**
   - `thm:subadditivity`(ii): unpacked into 4 numbered steps with explicit constants ($\frac{49}{32}L_m$, $16\sqrt{2}L_m$, $32\sqrt{2}C_B L_m$), renamed $\bar{\sigma} \to \bar{s}$ and $Z_j \to \tilde{Z}_j$, and explicitly checked all Bikelis hypotheses.
   - `thm:subadditivity`(iii)(b): derived the exact change-of-variables identity $\kappa_1(Y_j/\sqrt{\Theta_b}, G_j/\sqrt{\Theta_b}) = \Theta_b^{-1/2}\int w(x/\sqrt{\Theta_b})|D_j(x)|\,dx$ and proved the three-case bound $w(x/\sqrt{\Theta_b}) \le \Theta_b^{-1}w(x)$ explicitly.
   - `thm:k2_bilinear_key`: separated positive ($\mathcal{M}_+, \mathcal{T}_+$) and negative ($\mathcal{M}_-, \mathcal{T}_-$) outer tiles with explicit overlap count ($\le 3$), renamed $L_1(l) \to L_{1,l}$, and proved the Riemann sum bound $\sum_{\mathcal{T}} L_{1,l} \le (1 + L_1/2)\delta_*^{-1}$.
   - `thm:W1_kblock_phase`(ii): computed the explicit Lipschitz constant $\Lambda_k = (2^k-1)p_0^{k-1}L_1$ with binomial coefficients and explicit interval length $\ell_k(r) = c_k' r$.
   - `thm:subadditivity`(iv): unified roles of $(Y_1, Y_2)$ with $C_{\mathrm{gauss}}$, provided an explicit single $q$-independent dominating function on $(-\infty, M_q]$, kept the limit order $q \to 0^+$ then $\varepsilon \to 0^+$ unambiguous, and stated explicit bounds $1.9451967 < C_{\mathrm{gauss}} < 6.60$ and $C_{\mathrm{sub},2} < 22.60$.
   - `thm:k4_kolmogorov`: explicitly justified the vanishing Stieltjes IBP boundary terms via $|D_4| \le 1$ and exponential decay of $g_h$.
7. **`R2-M7` (Lean 4 precision & disclosure — GPT M6, Blind Claude/GPT, Claude m13–m14):**
   - Updated `w1_from_kappa1_balance` in `CoreLemmas.lean` to match the manuscript's actual domain $\varepsilon \in (0, 1]$ and `max` conclusion, added `hM0 : 0 ≤ M` to `k2_rearrangement_exponent`, removed obsolete docstring labels, and stated the narrow auxiliary scope of `CoreLemmas.lean` clearly in `main.tex` and `docs/proof_map.md`.
   - Removed the undocumented `0.971` / $\mathcal{R}_m$ claim from Section~\ref{sec:open_problems}, dropped unused `bobkov2026`, cleaned stale labels across `docs/`, and synced `docs/lit_matrix.md` (`mattner2024` Thm~3.2 seminorm) and `docs/notation.md`.

### Round 1 (Internal — Gemini) — All 6 Resolved Previously

- `M1` (`lem:one_sided_lip`(ii)): added $\Theta \in (0,1]$ and full ramp $H = M/L$, fixed $W_1$ intermediate bound to $3\max(\|D\|_\infty^{2/3}\kappa^{1/3}, \kappa)$.
- `M2` (`thm:W1_kblock_phase`(i) $k=2$): corrected constant to $8\sqrt{3}(192)^{1/12}$.
- `M3` (`thm:W1_kblock_phase`(ii)): restricted $Y_r^{\otimes k}$ lower bound to $k \in \{1, 2, 3\}$ with explicit $O(r^5)$ cross-term bound.
- `M4` (`thm:k4_kolmogorov`): fixed Gaussian smoothing derivation and Stieltjes IBP sign.
- `M5` (`prop:lattice_nogo`): replaced variance adjustment with exact $h\mathbb{Z}$ IVT discretization + Chebyshev/pigeonhole.
- `M6` (`thm:subadditivity`(iv)): fixed integral split at $M_q = \sqrt{4\log(1/q)}$.

---

## Blind Proof Reconstruction

- **Claude (`Claude Sonnet 5.6`, Blind):** Independently reconstructed every theorem and lemma (`thm:W1_kblock_phase` constants $48$ and $8\sqrt{3}(192)^{1/12}$ matched verbatim, `thm:k2_bilinear_key`, `thm:k4_kolmogorov`, `thm:subadditivity` including the factor $16$ for $R_2$), caught the reversed inequality (`E1`), rounding error `1.945197` (`E2`), lattice-nogo wording (`E3`), and the $\varepsilon \in (0,1]$ Lean discrepancy in `w1_from_kappa1_balance` — all resolved above.
- **OpenAI (`GPT-6`, Blind):** Flagged block-vs-summand distinction, conditional nature of `thm:subadditivity`(iii)–(iv), narrow auxiliary scope of Lean `CoreLemmas.lean`, and missing `0 ≤ M` in `k2_rearrangement_exponent` — all resolved above.
- **Grok (`Grok-4.5`, Blind):** Reconstructed the full lemma architecture and independently back-translated all 12 Lean declarations in `CoreLemmas.lean`, highlighting tiling zero-log risk and $\theta_{\min}$-uniformity — both now written out line-by-line in `04_proofs.tex`.
- **Gemini (`gemini-neon`, Round 1 Blind):** Independently reconstructed 9 of 10 labeled results and caught Round 1 issues M1–M3.

---

## Verification Summary (Post-Revision)

- **LaTeX:** `build_latex.py --paper 2026-rotar-kblock-phase-transition` — 0 errors, 0 undefined citations, 0 undefined references, 0 overfull hboxes.
- **Bibliography & Attribution:** `verify_bib.py --offline` (18/18 entries verified / manual-verified) and `attribution_audit.py` PASSED.
- **Python Checks:** `run_py_check.py --script code/python/verify_core_lemmas.py` PASSED (symbolic factorizations, differential evolution, 50-digit `mpmath` certification `1.94519673139...`, `C_gc < 6.60`, `C_sub,2 < 22.60`, and Sheppard sign `-h^2/12`).
- **Lean 4 (Auxiliary Tier 2):** `lean_audit.py --build` PASSED — 7/7 declarations in `CoreLemmas.lean` with `sorry = 0` and axioms strictly `[propext, Classical.choice, Quot.sound]`.
- **Claims & Hypotheses (`--strict`):** All 11 claims in `docs/proof_map.md` and `docs/hypotheses.md` synced and verified.
