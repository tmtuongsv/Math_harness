# Research Log — Sharp k-Block Phase Transitions in Wasserstein-1 and Kolmogorov Distances under the Truncated Rotar Functional

Record hypotheses, symbolic checks, counterexamples, dead ends, and breakthroughs chronologically.

## 2026-12-23 — Project Initialized

- **Goal:** Establish problem setup, assumptions, and notation.
- **Next Steps:** Populate literature matrix in `docs/lit_matrix.md` and formalize Tier 1 statements in `Papers.Y2026RotarKblockPhaseTransition.Statements`.

## 2026-12-23 — Promoted from Step 0 Idea (`ideas/2026-rotar-kblock-phase-transition`)

- Imported blueprint and brainstorming records from `ideas/2026-rotar-kblock-phase-transition/`.
- See `docs/idea_blueprint.md` and `docs/brainstorm_log.md` for candidate theorems, toy checks, and dead ends.

## 2026-12-26 — Round 2 External Multi-Family Referee Revision & Submit Gate Passed

- **Imported 6 external review files** (`claude-sonnet-5-6`, `gpt-6`, `grok-4` / `Grok-4.5`, full + blind) into `docs/referee_events.jsonl` and `docs/referee_raw/external_round2_import.md`.
- **Key mathematical & audit fixes resolved:**
  - Fixed reversed inequality directions in `01_intro.tex` and `rem:fourier_w1_barrier` (compare exponents $k/(3k+1) < 1/3$ and $2k/(6k+1) < 1/3$).
  - Unified $C_0 \ge C_{\mathrm{gauss}} > 1.9451967$ (`1.94519673139...`, 50-digit `mpmath` verified; removed erroneous rounding `1.945197`).
  - Corrected Sheppard correction sign in `prop:lattice_nogo` to $\sigma_h^2 = 1/k - h^2/12 + O(h^4)$ (verified numerically) and fixed the $O(h)$ upper bound via $\|D_b\|_\infty = O(h)$ + Young's inequality.
  - Added and proved Proposition `prop:kolmogorov_lower` establishing the general $k$-block Kolmogorov lower-bound ceiling $\min(k/4, 1)$.
  - Added self-contained 4-line proof of Reverse Hardy–Littlewood via Tonelli + Fréchet–Hoeffding on $((0,1)^k, \mathrm{Leb}^{\otimes k})$ (downgraded `lieb2001` to `background`), explicit 4-step Bikelis truncation, explicit rescaling identity for `thm:subadditivity`(iii)(b), explicit $\mathcal{M}_\pm, \mathcal{T}_\pm$ outer-tile audit in `thm:k2_bilinear_key`, explicit $\Lambda_k = (2^k-1)p_0^{k-1}L_1$ in `thm:W1_kblock_phase`(ii), single dominating function for DCT in `thm:subadditivity`(iv), and verified citations `tran2026sharp` & `goldstein2010`.
  - Tightened `CoreLemmas.lean` (`w1_from_kappa1_balance` on $\varepsilon \in (0,1]$ with `max` branch; `0 ≤ M` in `k2_rearrangement_exponent`; 7/7 declarations axiom-clean, `sorry = 0`).
- **Status:** `T1=9/9`, 4 model families (`claude`, `gemini`, `grok`, `openai`), `H1` confirmed, `docs/novelty_signoff.json` recorded, `release_gate.py --level submit` **PASSED**; Vietnamese summary exported to `docs/tom_tat_bai_bao.qmd` / `docs/tom_tat_bai_bao.pdf`.

## 2026-12-27 — External Round 2 Revision (`e_k -> 1` Kolmogorov Recursion & Proof Hardening)

- **Imported 7 external Round 2 review reports** (`gpt-6`, `claude-sonnet-5-6`, `Grok-4.5`, `Perplexity` — 3 full + 4 blind including Tier 0, Tier 1, and Blind Lean) archived in `docs/referee_pack/round2/` and `docs/referee_raw/external_round3_import.md`.
- **Headline mathematical upgrade:** Upgraded `thm:k4_kolmogorov` via recursive Stieltjes Gaussian smoothing ($R_k = R_3 * R'_{k-3}$) to all $k \ge 4$ with explicit exponents $e_k = (1 + e_{k-3})/2$ ($e_4 = 5/8$, $e_5 = e_6 = 3/4$, $e_7 = 13/16$, $e_8 = 7/8$, $\dots \to 1$ exponentially fast: $1 - e_k \le \frac{3}{4}\cdot 2^{-\lfloor (k-1)/3\rfloor}$), with table-free smoothing constants $9/8, 9/2$ ($\overline{\Phi}(2) < \phi(2)/2 < 1/36$).
- **Technical fixes & proof hardening:**
  - Restated multilinear remainder bounds (`thm:W1_kblock_phase`(i), `thm:k2_bilinear_key`, `lem:proper_subsets`) for arbitrary independent blocks with $\Theta_b \in [c_0, 1]$ (not requiring $\sum \Theta_b = 1$) and wrote out the explicit $L^1$ Gaussian derivative bound in `lem:proper_subsets`.
  - Fixed DCT majorant on $[b_q, 0)$ in `thm:subadditivity`(iv) ($\Phi_\varepsilon\mathbf{1}_{x<-1/2} + \mathbf{1}_{-1/2\le x\le 1} + \overline{\Phi}_\varepsilon\mathbf{1}_{x>1}$) and fixed the factor $2$ in $2\int_1^\infty x\overline{\Phi}(x/\sqrt{\varepsilon})\,dx$ via explicit split at $x_q = \sqrt{\varepsilon}\overline{\Phi}^{-1}(q)$.
  - Added Lemma `lem:lattice_w1_lb` ($W_1(P, Q_\Theta) \ge \frac{q_\Theta(1)}{4}h$ on $[-1, 1]$) for both `prop:lattice_nogo` and Rademacher arrays, proved Rademacher $\kappa_b \le C_B/\sqrt{km}$ via Bikelis + $\int |u|(1+|u|)^{-3}\,du = 1$, proved the Gaussian shift/scale lemma with explicit universal constant $C'' = 9$, and stated Bikelis \cite[Thm.~1]{bikelis1966} explicitly (adding verified citation `chen2001` and `arXiv:2612.31053` for `tran2026sharp`).
  - Disambiguated notation ($I_l \to T_l$ tiles, $\Delta_k A \to \mathcal{D}_j A$, $L_m \to \Lambda_m$, $M \to M_{\mathrm{blk}}$, $C_1 \to K_{\mathrm{Lyap}} / C_{\mathrm{gc},1}$), sharpened block-vs-summand and $c_0 = 1/k$ framing, and expanded `CoreLemmas.lean` to 10/10 zero-`sorry` axiom-clean declarations (adding `rotarPrim_hasDerivAt`, `k2_rearrangement_exponent_symm`, `kolmogorov_recursion_balance`).
- **Status:** `manuscript_hash = c93cf18bc706b257`, LaTeX `0 errors / 0 overfull hbox`, `19/19` bib, `10/10` Lean axiom-clean, `12/12` claims strict-clean, `Tier 1 = 9/9`.
