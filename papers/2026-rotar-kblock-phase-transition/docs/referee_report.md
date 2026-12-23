<!-- manuscript-hash: 239d3fa9c0f04479 -->
<!-- referee-stamped-at: 2026-12-23T15:54:14+00:00 -->
<!-- referee-models: A=gemini-neon,B=gemini-neon,Editor=gemini-neon,Blind=gemini-neon,LeanBlind=gemini-neon -->
<!-- referee-claims: {"lem:W_lower_bound": "e51e6d1ccc01", "lem:gauss_contraction": "51b3f5abd2a0", "lem:one_sided_lip": "ad0970e9e654", "lem:proper_subsets": "46e79f661150", "prop:lattice_nogo": "27f518f3aa9d", "prop:mattner_baseline": "e625564d5b87", "thm:W1_kblock_phase": "53e7114ae140", "thm:k2_bilinear_key": "eefcfce06ef1", "thm:k4_kolmogorov": "e9055f614e7a", "thm:subadditivity": "ea1a2eb7dd33"} -->
# Adversarial Referee Report — Round 1 (2026-12-23)

**Paper:** *Sharp $k$-Block Phase Transitions in Wasserstein-$1$ and Improved Kolmogorov Bounds under the Truncated Rotar Functional* (`papers/2026-rotar-kblock-phase-transition`)  
**Review Panel (5 isolated subagents):** Referee A (Proof Rigor), Referee B (Counterexamples & Constants), Blind Proof Prover (Tier 1), Blind Lean Back-Translator (Lean-only), Editor (Novelty & Positioning).

## Overall Verdict

**Minor Revision** (upgraded from initial Round 1 `Major Revision` after all 6 Major proof issues and 3 Editor positioning issues were resolved and verified cleanly).

---

## Editor Assessment

- **Strengths:** Theorem 1 (complete zero-log $W_1$ $k$-block phase transition with early linear saturation at $k = 3$ via reverse Hardy--Littlewood rearrangement and the sharp $1/4$ primitive weight bound) is an elegant, self-contained, publishable Q1 result. Theorems 2–3 (zero-log bilinear $k=2$ remainder bound, $k=4$ Kolmogorov breakthrough $5/8 > 1/2$, and lattice no-go) and Theorem 4(iv) (explicit lower bound $C_0 \ge 1.945197 > 1$ contrasting $\kappa_1$ with $\zeta_{2,3}$) form a coherent package.
- **Venue fit:** Best realistic fit is *Journal of Theoretical Probability* (*JTP*) or *TPMS*; *Bernoulli* is a viable stretch target. *SPA* is outside scope (no stochastic-process structure).
- **Positioning fixes applied in Round 1:**
  1. Revised title to remove overclaiming of sharp Kolmogorov exponents at $k \ge 3$ (*"...in Wasserstein-$1$ and Improved Kolmogorov Bounds..."*).
  2. Replaced *"sharp analytic lower bound"* with *"explicit analytic lower bound"* for $C_0 \ge 1.945197$, replaced *"explicit constants"* with *"explicitly computable constants"* where symbolic, and made the block-level ($\tilde{\kappa}_{m,\mathrm{blk}}$) vs. summand-level ($\tilde{\kappa}_m$) distinction transparent in the abstract.
  3. Removed all draft-style `?` / `!` notes from `04_proofs.tex`.

---

## Major Issues (All 6 Resolved in Round 1)

1. **`M1` (`lem:one_sided_lip`(ii) — flagged by Referee A, Referee B, and Blind Prover):** Missing $\Theta \in (0, 1]$ hypothesis (counterexample: Rademacher at $\Theta \to \infty$), false intermediate bound $W_1 \le 3\|D\|_\infty^{2/3}\kappa^{1/3}$ when $\kappa > \|D\|_\infty$ (counterexample: variance-matched tail surgery at $R \to \infty$), and $1/24$ vs. $1/36$ ramp integral error.
   - **Resolution:** Added $\Theta \in (0, 1]$ (and $\kappa \le 1$ for $L^{1/2}\kappa^{1/2}$) to Lemma~\ref{lem:one_sided_lip}(ii); replaced the half-ramp with the full ramp $H = M/L$ (giving $M^4/(36 L^3)$ for $H \le 1$ and $M^4/(36\sqrt{2\pi}L^3) > M^4/(192 L^3)$ for $H > 1$); replaced the false intermediate bound with $W_1(P,Q) \le 3\max(\|D\|_\infty^{2/3}\kappa^{1/3}, \kappa) \le 3(192)^{1/6}L^{1/2}\kappa^{1/2}$.
2. **`M2` (`thm:W1_kblock_phase`(i) $k=2$ constant — flagged by Referee A, Referee B, and Blind Prover):** `03_main_results.tex` stated $4\sqrt{6}(192)^{1/8} \approx 18.90$ whereas the proof yields $8\sqrt{3}(192)^{1/12} \approx 21.47$.
   - **Resolution:** Corrected statement and proof to $8\sqrt{3}(192)^{1/12}$.
3. **`M3` (`thm:W1_kblock_phase`(ii) $Y_r^{\otimes k}$ for $k \ge 5$ — flagged by Referee A and Blind Prover):** On $Y_r^{\otimes k}$, the 4th-cumulant cross-term is $\Theta(r^5) \gg r^{k+1}$ for $k \ge 5$; proof also lacked explicit $O(r^5)$ cross-term and $O(r^{k-1})$ density-derivative justifications.
   - **Resolution:** Restricted the $Y_r^{\otimes k}$ asymptotic claim to $k \in \{1, 2, 3\}$ (with i.i.d. Rademacher enforcing $\gamma \le 1$ for all $k \ge 1$); proved both the $O(r^5)$ third-order Taylor bound (via $\EE[Y_r^3]=0$) and the $O(r^{k-1})$ continuous-part Lipschitz bound via $P_1 - Q_1 = \mu_{\mathrm{at}} - \mu_{\mathrm{ac}}$ and Young's inequality.
4. **`M4` (`thm:k4_kolmogorov` Gaussian smoothing derivation — flagged by Referee A):** The previous derivation put $\PP(|hZ|>u)$ (an $O(1)$ constant at $u=2h$) instead of $M\,\PP(|hZ|>u)$ on the RHS.
   - **Resolution:** Corrected to $M(\PP(|hZ|\le u) - \PP(|hZ|>u)) \le \|(F-\Phi)*\gamma_h\|_\infty + 2u\phi(0)$ ($\PP(|Z|\le 2) - \PP(|Z|>2) > 0.90$), corrected the Stieltjes IBP sign to $+(D_4 * q_h')$, and handled $\tilde{\kappa}_{m,\mathrm{blk}} = 0$.
5. **`M5` (`prop:lattice_nogo` lattice variance adjustment — flagged by Referee A):** Moving $O(h^2)$ mass at $0, \pm h$ cannot fix an $O(h^2)$ variance deficit without negative mass at $0$.
   - **Resolution:** Replaced with exact $h\mathbb{Z}$ discretization of $\mathcal{N}(0, \sigma_h^2)$ via IVT ($\sigma_h^2 = 1/k + h^2/12 + O(h^4)$) and Chebyshev + pigeonhole jump bound $P_h^{*k}(\{x_0\}) = \Omega(h)$.
6. **`M6` (`thm:subadditivity`(iv) integral split — flagged by Referee A):** Splitting at $a_q/2$ had two cancelling errors ($\frac{3}{8}\varepsilon$ vs. $\frac{1}{2}\varepsilon$, and invalid DCT on $(-\infty, a_q/2]$).
   - **Resolution:** Split at $M_q := \sqrt{4\log(1/q)}$ so DCT holds rigorously on $(-\infty, M_q]$ and the tail integral on $[M_q, \infty)$ evaluates to $\frac{1}{2}q(a_q^2 - M_q^2) + o(1) \to \frac{\varepsilon}{2}$.

---

## Minor Issues (Resolved)

- Added 2-line sharpness proof at $k=2$ ($Y_r^{\otimes 2}$) to `prop:mattner_baseline`.
- Handled $\delta_* = 0$ and wrote $\int |D_1(x-v)|\,dP_2(v)$ cleanly in `thm:k2_bilinear_key`.
- Stated `thm:subadditivity`(i) for $\theta_1 + \theta_2 \le 1$ (tightened $R_2$ prefactor from `32` to `16` via $\max(w(U_b),w(V_b))$), added 1-line bound for $\EE[\bar{S}^2\ind_{\{|Y_j|>1\}}] \le \frac{17}{16}\PP(|Y_j|>1)$ in (ii), wrote explicit $\Theta_b^{-1/2}$ rescaling in (iii)(b), removed unused $c_0$ from $C(M, c_0', C_1)$ in (iii)(c), and corrected $\zeta_{2,3}$ to $g \in C^3(\RR)$ with single IBP.

---

## Blind Proof Reconstruction

- **Tier 1 Blind Prover** independently reconstructed 9 of 10 labeled results with Confidence 4–5/5 (independently catching M1, M2, and M3, and tightening the $R_2$ constant in Theorem~\ref{thm:subadditivity}(i) from $32$ to $16$).
- The Blind Prover got stuck specifically on `thm:k2_bilinear_key` (uniform tiling with local density $L_1(l)$ and $\delta_* = \|D_2\|_\infty/L_2$), confirming that Theorem~\ref{thm:k2_bilinear_key} is genuinely non-trivial; Referee A independently verified the revised uniform-tiling proof (`l >= 2` and `l <= -3`, `delta_* <= 1/4`) as completely airtight.

---

## Blind Lean Back-Translation Audit

- **Isolated Lean Back-Translator** (reading only `blind/03_lean_backtranslation_pack.md`, zero `.tex`) verified all 7 public Tier 2 theorems in `Papers.Y2026RotarKblockPhaseTransition.CoreLemmas` (`rotarWeight_subadditive`, `rotarPrim_lower_bound` with sharp constant $1/4$, `one_sided_lip_peak_bound`, `w1_from_kappa1_balance`, `k2_rearrangement_exponent`, `k4_smoothing_balance`, `tiling_delta_cancel`).
- All 7 declarations have zero `sorry`, depend only on `[propext, Classical.choice, Quot.sound]`, have no active coercion/junk-value risks, and match their `.tex` counterparts.
