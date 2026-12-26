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
