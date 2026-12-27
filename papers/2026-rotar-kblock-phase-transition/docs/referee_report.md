<!-- manuscript-hash: 91c4bc693a4380c5 -->
<!-- referee-stamped-at: 2026-12-27T08:34:41+00:00 -->
<!-- referee-models: A=claude-sonnet-5-6+gpt-6+grok-4.5+gemini-neon,B=claude-sonnet-5-6+gpt-6+gemini-neon,C=claude-sonnet-5-6+gpt-6+grok-4.5+perplexity,Editor=claude-sonnet-5-6+gpt-6+grok-4.5+gemini-neon,Blind=gpt-6+claude-sonnet-5-6+grok-4.5+perplexity+gemini-neon -->
<!-- referee-claims: {"lem:W_lower_bound": "7d0998168faf", "lem:gauss_contraction": "ad4bc547364d", "lem:lattice_w1_lb": "75f6eb7b95ce", "lem:one_sided_lip": "f0be060f528b", "lem:proper_subsets": "d8c5376c48af", "prop:kolmogorov_lower": "dded732fd1cb", "prop:lattice_nogo": "987780ab9355", "prop:mattner_baseline": "4fe71ee4eb3a", "thm:W1_kblock_phase": "1d6e1d718c7d", "thm:k2_bilinear_key": "715b850b1112", "thm:k4_kolmogorov": "f198970bdeec", "thm:subadditivity": "e02000e51021"} -->
# Adversarial Referee Report — Rounds 1–3 (Internal + Two Multi-Family External Rounds)

**Paper:** *Sharp $k$-Block Phase Transitions in Wasserstein-$1$ and Improved Kolmogorov Bounds under the Truncated Rotar Functional* (`papers/2026-rotar-kblock-phase-transition`)  
**Review Rounds:**
- **Internal Round (2026-12-23, Gemini family):** 5 isolated subagents (`gemini-neon`: Referee A, Referee B, Editor, Blind Prover, Blind Lean Back-Translator).
- **External Round 1 (2026-12-26, Claude + OpenAI/GPT + Grok — hash `239d3fa9c0f04479`):** 6 independent external files (3 Full + 3 Blind) archived in `docs/referee_pack/round1/` and git-tracked in `docs/referee_raw/round1/`.
- **External Round 2 (2026-12-27, Claude + OpenAI/GPT + Grok + Perplexity — hash `f3315697155f7dbd`):** 7 independent external reports (3 Full + 4 Blind including Blind Tier 0, Blind Tier 1, and Blind Lean) archived in `docs/referee_pack/round2/` and git-tracked in `docs/referee_raw/round2/`:
  - **OpenAI (`gpt-6`):** `referee_report_2026_rotar_kblock.md` (Full — Major Revision).
  - **Claude (`claude-sonnet-5-6`):** `referee_report_2026-rotar-kblock-phase-transition.md` (Full — Major Revision) & `round2_blind_tier0_claude-sonnet-5-6_2026-rotar-kblock-phase-transition.md` (Blind Tier 0).
  - **Grok (`Grok-4.5`):** `round2_full_review_grok-4.5_2026-rotar-kblock-phase-transition.md` (transcribed from `Phản Biện Và Lưu File Markdown.pdf`, Full — Minor Revision) & `round2_blind_tier1_grok-4.5_2026-rotar-kblock-phase-transition.md` (Blind Tier 1).
  - **Perplexity (`Perplexity`):** `round2_blind_tier0_perplexity_2026-rotar-kblock-phase-transition.md` (Blind Tier 0) & `round2_blind_lean_perplexity_2026-rotar-kblock-phase-transition.md` (Blind Lean).
- **External Round 3 — Convergence Round (2026-12-27, Claude + OpenAI/GPT — hash `c93cf18bc706b257`):** 4 independent external reports (2 Full + 2 Blind/Lean) archived in `docs/referee_pack/round3/` and automatically git-tracked in `docs/referee_raw/round3/`:
  - **Claude (`claude-sonnet-5-6`):** `round3_full_review_claude-sonnet-5-6_2026-rotar-kblock-phase-transition.md` (Full — **Minor Revision, `Major Issues: None found.`**) & `round3_blind_lean_claude-sonnet-5-6_2026-rotar-kblock-phase-transition.md` (Lean back-translation).
  - **OpenAI (`gpt-6`):** `round3_full_review_gpt-6_2026-rotar-kblock-phase-transition.md` (Full — **Minor Revision, no fatal mathematical error**) & `referee_report_round3_gpt-6_2026-rotar-kblock-phase-transition.md` (Blind Tier 1 + Tier 0 + Lean).

---

## Overall Verdict

**Accept (converged after 3 external rounds — 22 total full & blind reviews across 5 model families).** Both External Round 3 full referees (`claude-sonnet-5-6` with `Major Issues: None found.` and `gpt-6` with zero fatal mathematical errors) returned **Minor Revision**, confirming the recursive Kolmogorov theorem $e_k = (1 + e_{k-3})/2 \to 1$, Lemma~\ref{lem:lattice_w1_lb}, the shift/scale bound $C'' = 9$, and the fixed DCT proof. All Round 3 minor issues (Markdown `**no**` typo, one-sided truncation events, $m \ge 256$ cell bound, ramp-minimization monotonicity, Mattner Lem 4.5 ledger wording, pure analytic $C_{\mathrm{gc},1} < 4.82 < 6.60$ bound, and self-contained $\kappa_1(Y_r,Z)=\Theta(r^4)$) have been resolved with zero new theorems added (true convergence); `gpt-6`'s Sheppard sign remark (`m1`) was refuted analytically and numerically (`verify_core_lemmas.py`, $\Var(P_{h,\sigma}) = \sigma^2 + h^2/12 + O(h^4) \implies \sigma_h^2 = 1/k - h^2/12 + O(h^4)$).

---

## Editor Assessment

- **Consensus Strengths:** All five model families confirmed that the sharp-exponent $W_1$ $k$-block phase transition $\min((k+1)/4, 1)$ with early linear saturation at $k = 3$ (prefactor $48$), the unconditional zero-log bilinear $k = 2$ remainder bound, the recursive Kolmogorov exponents $e_k \to 1$ ($k \ge 4$), and the two-summand subadditivity + $C_{\mathrm{gauss}} > 1.9451967$ lower bound are genuine advances not deducible by rescaling from Mattner (2024) or classical ideal metrics.
- **Positioning & Transparency Strengthened in External Round 2:**
  1. Explicitly stated in the Abstract and Introduction that our phase-transition bounds hold in the **block-level** functional $\tilde{\kappa}_{m,\mathrm{blk}}$ whereas Fourier bounds lift for free to $\tilde{\kappa}_m$; transferring to $\tilde{\kappa}_m$ is proved in the three regimes of Theorem~\ref{thm:subadditivity}(iii), while the unconstrained arbitrary-$m$ lift is prominently highlighted as an open problem (Claude M2, Grok M3).
  2. Explicitly framed Proposition~\ref{prop:kolmogorov_lower} (and the $k = 1$ $W_1$ rate) as recalled/adapted from the companion paper `tran2026sharp` (`arXiv:2612.31053`), added its arXiv identifier to `references.bib`, and added Chen and Shao \cite{chen2001} (`doi:10.1007/pl00008782`) for comparison in Theorem~\ref{thm:subadditivity}(ii) (Claude M3, m7).
  3. Moderated sharpness wording throughout to *"sharp uniformly over the admissible $k$-block class (already attained at $c_0 = 1/k$)"* (GPT M6), replaced *"1/2 ceiling"* with *"1/2 baseline"* (Claude m5), and explicitly noted that $e_k$ is not claimed optimal for individual finite $k \ge 4$ (Claude Blind Tier 0).
  4. Added `rotarPrim_hasDerivAt` ($W' = w$), `k2_rearrangement_exponent_symm` ($(\kappa_1\kappa_2)^{3/8}$), and `kolmogorov_recursion_balance` ($e_k = (1+e_{k-3})/2$) to `CoreLemmas.lean` (10/10 zero-`sorry`, axiom-clean auxiliary lemmas), while preserving full transparency that main probabilistic proofs live in LaTeX.
- **Venue Fit:** *Theory of Probability and Mathematical Statistics (TPMS)* or *Journal of Theoretical Probability (JTP)* (with *Bernoulli* as an ambitious target).

---

## Major Issues

All External Round 2 major issues (`E2-M1`–`E2-M8`), External Round 1 issues (`R2-M1`–`R2-M7`), and Internal Round issues (`M1`–`M6`) have been resolved and verified cleanly:

**External Round 2 (2026-12-27: GPT-6, Claude Sonnet 5.6, Grok-4.5, Perplexity) — All Resolved:**

1. **`E2-M1` (Recursive Kolmogorov exponents $e_k \to 1$ for $k \ge 4$ — Claude M1):** Applying $R_k = R_3 * R'_{k-3}$ with Theorem~\ref{thm:W1_kblock_phase}(i) ($j=3$), Theorem~\ref{thm:k2_bilinear_key}, and Stieltjes Gaussian smoothing yields $e_k = (1 + e_{k-3})/2 \to 1$.
   - **Resolution:** Upgraded Theorem~\ref{thm:k4_kolmogorov} to all $k \ge 4$ with closed-form $e_{3q+1} = 1 - \frac{3}{4\cdot 2^q}$ and $e_{3q+2} = e_{3q+3} = 1 - \frac{1}{2\cdot 2^q}$ ($5/8, 3/4, 3/4, 13/16, 7/8, \dots \to 1$), proved by induction via Bergstr\"om smoothing (`\eqref{eq:rk_induction}`) with table-free smoothing constants $9/8$ and $9/2$ ($\overline{\Phi}(2) < \phi(2)/2 < 1/36$, resolving GPT m1), and verified symbolically in `verify_core_lemmas.py` and Lean (`kolmogorov_recursion_balance`).
2. **`E2-M2` (Subsystem variance hypothesis $\sum \Theta_b \le 1$ — Claude m1):** Theorems~\ref{thm:W1_kblock_phase}(i) and~\ref{thm:k2_bilinear_key} were applied to subsets of blocks whose variances sum to $< 1$.
   - **Resolution:** Restated the multilinear remainder bounds in `thm:W1_kblock_phase`(i), `thm:k2_bilinear_key`, and `lem:proper_subsets` for arbitrary independent mean-zero blocks with $\Theta_b \in [c_0, 1]$ (without assuming $\sum \Theta_b = 1$), and wrote out the explicit $L^1$ Gaussian derivative constant in `lem:proper_subsets` (GPT m2).
3. **`E2-M3` (DCT majorant bug on $[b_q, 0)$ & factor-$2$ typo in `thm:subadditivity`(iv) — Claude m2, T1):** The old majorant failed on $[b_q, 0)$ where $1 - q - \Phi_\varepsilon(x) > \Phi_\varepsilon(x)$ near $0^-$, and the $[1, a_q]$ contribution added a second $\int_1^\infty x\overline{\Phi}(x/\sqrt{\varepsilon})\,dx$.
   - **Resolution:** Replaced the dominating function on $(-\infty, 1] \cup [a_q, \infty)$ with the $q$-independent majorant $\Phi_\varepsilon(x)\mathbf{1}_{\{x<-1/2\}} + \mathbf{1}_{\{-1/2\le x\le 1\}} + \overline{\Phi}_\varepsilon(x)\mathbf{1}_{\{x>1\}}$, explicitly split $[1, a_q]$ at $x_q := \sqrt{\varepsilon}\overline{\Phi}^{-1}(q)$ to recover $2\int_1^\infty x\overline{\Phi}(x/\sqrt{\varepsilon})\,dx$, and verified numerically in Python.
4. **`E2-M4` (Self-contained lattice $W_1$ lower bound & Bikelis Rademacher bound — GPT M1, M4):** Replaced hand-waved "local CLT / Berry--Esseen" and unquantified lattice constancy.
   - **Resolution:** Added Lemma~\ref{lem:lattice_w1_lb} proving $W_1(P, Q_\Theta) \ge \frac{q_\Theta(1)}{4}h$ on $[-1, 1]$ in 5 lines, used it for both `prop:lattice_nogo` and Rademacher $W_1(S_m/\sqrt{m}, Z) \ge \frac{\phi(1)}{2\sqrt{m}}$, and proved $\kappa_b \le C_B/\sqrt{km}$ via Bikelis's non-uniform bound \cite[Thm.~1]{bikelis1966} and $\int_{\RR}|u|(1+|u|)^{-3}\,du = 1$ (with matching lower bound on $[1/2, 1]$).
5. **`E2-M5` (Explicit Gaussian shift/scale lemma & Bikelis statement — GPT M2, M5; Claude m7):**
   - **Resolution:** Proved the shift/scale bound in `thm:subadditivity`(ii) step~(4) explicitly by splitting $|x| \le 1$ and $|x| > 1$ ($|t| \ge \frac{3}{4}|x| > \frac{1}{2}|x|$) with explicit universal constant $C'' = 9$ (verified numerically in Python); stated the exact hypotheses and conclusion of Bikelis \cite[Thm.~1]{bikelis1966} inline (noting equivalence of $(1+|u|)^{-3}$ and $(1+|u|^3)^{-1}$) and cited Chen and Shao \cite{chen2001}.
6. **`E2-M6` (Quantitative $Y_r^{\otimes k}$ lower bound, constant `48`, and radial monotonicity — GPT M3; Grok M1, M2; Claude Blind):**
   - **Resolution:** Explicitly defined $\xi, \sigma_r$ inside `thm:W1_kblock_phase`(ii), verified that $\ell_k(r) \le \sigma_r/\sqrt{k} < 2\sigma_r/\sqrt{k}$ avoids all other atoms of $\mu_{\mathrm{at}}^{*k}$, displayed the uniform proper-subset bound $\frac{2^{2k+3}\phi(0)\|\phi'''\|_{L^1}}{3\sqrt{k}}r^5$ (explicitly using $|D_1(y)| \le p_0 \le 4\phi(0)r$), expanded $4 \cdot 12^{1/3}\cdot 12^{1/3}\cdot 12^{1/3} = 48$ in `thm:W1_kblock_phase`(i), and invoked radial monotonicity of $w$ explicitly in `lem:one_sided_lip`(ii).
7. **`E2-M7` (Block vs. summand positioning, companion attribution, and $c_0 = 1/k$ sharpness — Claude M2, M3; GPT M6; Grok M3):**
   - **Resolution:** Clarified $\tilde{\kappa}_{m,\mathrm{blk}}$ vs. $\tilde{\kappa}_m$ in Abstract/Intro/Table 1, highlighted the unconstrained arbitrary-$m$ lift as an explicit open problem in Intro and `thm:subadditivity`, attributed `prop:kolmogorov_lower` (and $k=1$ $W_1$) to `tran2026sharp` (`arXiv:2612.31053`), and moderated sharpness phrasing to *"uniformly over the admissible class (already at $c_0 = 1/k$)"*.
8. **`E2-M8` (Notation disambiguation & Lean alignment — Perplexity Blind, Claude m9–m10, GPT m3–m5):**
   - **Resolution:** Renamed tiling intervals $I_l \to T_l$ (eliminating collision with variance blocks $I_b$), renamed $\Delta_k A \to \mathcal{D}_j A$, $L_m \to \Lambda_m$, $M \to M_{\mathrm{blk}}$, $C_1 \to K_{\mathrm{Lyap}}$ / $C_{\mathrm{gc},1}$, removed unreferenced "Senatov (1980)" string, fixed `|\int f|` in `lit_matrix.md`, and added `rotarPrim_hasDerivAt`, `k2_rearrangement_exponent_symm`, and `kolmogorov_recursion_balance` to `CoreLemmas.lean` (cleaning stale comment labels).

*(Prior External Round 1 `R2-M1`–`R2-M7` and Internal Round `M1`–`M6` remain fully preserved and git-tracked in `docs/referee_raw/round1/`.)*

---

## Blind Proof Reconstruction

- **Claude (`claude-sonnet-5-6`, Round 2 Blind Tier 0):** Independently reconstructed all 4 headline theorems (`thm:W1_kblock_phase`, `thm:k2_bilinear_key`, `thm:k4_kolmogorov`, `thm:subadditivity`) from definitions + statements alone, verified `1.9451967314 > 1.9451967`, flagged under-defined $\xi, \sigma_r$ in `thm:W1_kblock_phase`(ii), and noted $5/8$ at $k=4$ is not claimed optimal (all addressed).
- **Perplexity (`Perplexity`, Round 2 Blind Tier 0 & Blind Lean):** Independently reconstructed all 4 headline theorems and back-translated all Lean declarations without `.tex`, catching the $I_l$ symbol collision (variance blocks vs. tiles) and the non-symmetric signature of `k2_rearrangement_exponent` (both fixed).
- **Grok (`grok-4.5`, Round 2 Blind Tier 1):** Independently reconstructed all 11 labeled results with zero suspected false claims.
- **Prior Rounds (`claude-sonnet-5-6`, `gpt-6`, `grok-4.5`, `gemini-neon`):** Full blind reconstructions archived in `docs/referee_pack/round1/` and `docs/referee_raw/`.

---

## Verification Summary (Post-Revision)

- **LaTeX:** `build_latex.py --paper 2026-rotar-kblock-phase-transition` — 0 errors, 0 undefined citations, 0 undefined references, 0 overfull hboxes.
- **Bibliography & Attribution:** `verify_bib.py --offline` (19/19 entries verified / manual-verified, including `chen2001` and `tran2026sharp` `arXiv:2612.31053`) and `attribution_audit.py` PASSED.
- **Python Checks:** `run_py_check.py --script code/python/verify_core_lemmas.py` PASSED (all Round 1 + Round 2 checks: $e_k$ recursion, $1 - 4\overline{\Phi}(2) > 8/9$, shift/scale $C'' = 9$, Bikelis integral $= 1$, 50-digit `1.94519673139...`, `C_gc < 6.60`, `C_sub,2 < 22.60`, Sheppard `-h^2/12`).
- **Lean 4 (Auxiliary Tier 2):** `lean_audit.py --build` PASSED (`4483 jobs`) — 10/10 declarations in `CoreLemmas.lean` with `sorry = 0` and axioms strictly `[propext, Classical.choice, Quot.sound]`.
- **Claims & Hypotheses (`--strict`):** All 12 claims in `docs/proof_map.md` and `docs/hypotheses.md` synced and verified.
