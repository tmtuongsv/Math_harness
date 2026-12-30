# Research Log — Sharp k-Block Phase Transitions in Wasserstein-1 and Kolmogorov Distances under the Truncated Rotar Functional

Record hypotheses, symbolic checks, counterexamples, dead ends, and breakthroughs chronologically.

## 2026-12-23 — Project Initialized

- **Goal:** Establish problem setup, assumptions, and notation.
- **Next Steps:** Populate literature matrix in `docs/lit_matrix.md` and formalize Tier 1 statements in `Papers.Y2026RotarKblockPhaseTransition.Statements`.

## 2026-12-23 — Promoted from Step 0 Idea (`ideas/2026-rotar-kblock-phase-transition`)

- Imported blueprint and brainstorming records from `ideas/2026-rotar-kblock-phase-transition/`.
- See `docs/idea_blueprint.md` and `docs/brainstorm_log.md` for candidate theorems, toy checks, and dead ends.

## 2026-12-26 — Round 2 External Multi-Family Referee Revision & Submit Gate Passed

- **Imported 6 external review files** (`claude-sonnet-5-6`, `gpt-6`, `grok-4` / `Grok-4.5`, full + blind) into `docs/referee_events.jsonl` and `docs/referee_raw/round1/`.
- **Key mathematical & audit fixes resolved:**
  - Fixed reversed inequality directions in `01_intro.tex` and `rem:fourier_w1_barrier` (compare exponents $k/(3k+1) < 1/3$ and $2k/(6k+1) < 1/3$).
  - Unified $C_0 \ge C_{\mathrm{gauss}} > 1.9451967$ (`1.94519673139...`, 50-digit `mpmath` verified; removed erroneous rounding `1.945197`).
  - Corrected Sheppard correction sign in `prop:lattice_nogo` to $\sigma_h^2 = 1/k - h^2/12 + O(h^4)$ (verified numerically) and fixed the $O(h)$ upper bound via $\|D_b\|_\infty = O(h)$ + Young's inequality.
  - Added and proved Proposition `prop:kolmogorov_lower` establishing the general $k$-block Kolmogorov lower-bound ceiling $\min(k/4, 1)$.
  - Added self-contained 4-line proof of Reverse Hardy–Littlewood via Tonelli + Fréchet–Hoeffding on $((0,1)^k, \mathrm{Leb}^{\otimes k})$ (downgraded `lieb2001` to `background`), explicit 4-step Bikelis truncation, explicit rescaling identity for `thm:subadditivity`(iii)(b), explicit $\mathcal{M}_\pm, \mathcal{T}_\pm$ outer-tile audit in `thm:k2_bilinear_key`, explicit $\Lambda_k = (2^k-1)p_0^{k-1}L_1$ in `thm:W1_kblock_phase`(ii), single dominating function for DCT in `thm:subadditivity`(iv), and verified citations `tran2026sharp` & `goldstein2010`.
  - Tightened `CoreLemmas.lean` (`w1_from_kappa1_balance` on $\varepsilon \in (0,1]$ with `max` branch; `0 ≤ M` in `k2_rearrangement_exponent`; 7/7 declarations axiom-clean, `sorry = 0`).
- **Status:** `T1=9/9`, 4 model families (`claude`, `gemini`, `grok`, `openai`), `H1` confirmed, `docs/novelty_signoff.json` recorded, `release_gate.py --level submit` **PASSED**; Vietnamese summary exported to `docs/tom_tat_bai_bao.qmd` / `docs/tom_tat_bai_bao.pdf`.

## 2026-12-27 — External Round 2 Revision (`e_k -> 1` Kolmogorov Recursion & Proof Hardening)

- **Imported 7 external Round 2 review reports** (`gpt-6`, `claude-sonnet-5-6`, `Grok-4.5`, `Perplexity` — 3 full + 4 blind including Tier 0, Tier 1, and Blind Lean) archived in `docs/referee_pack/round2/` and git-tracked in `docs/referee_raw/round2/`.
- **Headline mathematical upgrade:** Upgraded `thm:k4_kolmogorov` via recursive Stieltjes Gaussian smoothing ($R_k = R_3 * R'_{k-3}$) to all $k \ge 4$ with explicit exponents $e_k = (1 + e_{k-3})/2$ ($e_4 = 5/8$, $e_5 = e_6 = 3/4$, $e_7 = 13/16$, $e_8 = 7/8$, $\dots \to 1$ exponentially fast: $1 - e_k \le \frac{3}{4}\cdot 2^{-\lfloor (k-1)/3\rfloor}$), with table-free smoothing constants $9/8, 9/2$ ($\overline{\Phi}(2) < \phi(2)/2 < 1/36$).
- **Technical fixes & proof hardening:**
  - Restated multilinear remainder bounds (`thm:W1_kblock_phase`(i), `thm:k2_bilinear_key`, `lem:proper_subsets`) for arbitrary independent blocks with $\Theta_b \in [c_0, 1]$ (not requiring $\sum \Theta_b = 1$) and wrote out the explicit $L^1$ Gaussian derivative bound in `lem:proper_subsets`.
  - Fixed DCT majorant on $[b_q, 0)$ in `thm:subadditivity`(iv) ($\Phi_\varepsilon\mathbf{1}_{x<-1/2} + \mathbf{1}_{-1/2\le x\le 1} + \overline{\Phi}_\varepsilon\mathbf{1}_{x>1}$) and fixed the factor $2$ in $2\int_1^\infty x\overline{\Phi}(x/\sqrt{\varepsilon})\,dx$ via explicit split at $x_q = \sqrt{\varepsilon}\overline{\Phi}^{-1}(q)$.
  - Added Lemma `lem:lattice_w1_lb` ($W_1(P, Q_\Theta) \ge \frac{q_\Theta(1)}{4}h$ on $[-1, 1]$) for both `prop:lattice_nogo` and Rademacher arrays, proved Rademacher $\kappa_b \le C_B/\sqrt{km}$ via Bikelis + $\int |u|(1+|u|)^{-3}\,du = 1$, proved the Gaussian shift/scale lemma with explicit universal constant $C'' = 9$, and stated Bikelis \cite[Thm.~1]{bikelis1966} explicitly (adding verified citation `chen2001` and `arXiv:2612.31053` for `tran2026sharp`).
  - Disambiguated notation ($I_l \to T_l$ tiles, $\Delta_k A \to \mathcal{D}_j A$, $L_m \to \Lambda_m$, $M \to M_{\mathrm{blk}}$, $C_1 \to K_{\mathrm{Lyap}} / C_{\mathrm{gc},1}$), sharpened block-vs-summand and $c_0 = 1/k$ framing, and expanded `CoreLemmas.lean` to 10/10 zero-`sorry` axiom-clean declarations (adding `rotarPrim_hasDerivAt`, `k2_rearrangement_exponent_symm`, `kolmogorov_recursion_balance`).
- **Status:** `manuscript_hash = c93cf18bc706b257`, LaTeX `0 errors / 0 overfull hbox`, `19/19` bib, `10/10` Lean axiom-clean, `12/12` claims strict-clean, `Tier 1 = 9/9`.

## 2026-12-27 — External Round 3 Convergence (`Minor Revision`, 0 Major Mathematical Errors)

- **Imported 4 external Round 3 reports** (`claude-sonnet-5-6` Full `Minor Revision` with `Major Issues: None found.`, `gpt-6` Full `Minor Revision` with no fatal mathematical error, `GPT-6` Blind combined, `Claude Sonnet 5.6` Blind Lean) automatically archived into `docs/referee_raw/round3/`.
- **Final minor fixes applied (zero new theorems — true convergence):**
  - Fixed literal markdown `**no**` typo in `04_proofs.tex` and `in {$\mathbb{R}$}` in `ulyanov1977` (plus `number = {3}` in `bikelis1966`).
  - Replaced two-sided truncation events with one-sided events in `thm:subadditivity`(ii) step (2) so Tonelli gives exact factor $1/2$; tightened Rademacher cell threshold to $m \ge 256$ ($h_b \le 1/8$); tightened ramp-minimum monotonicity wording in `lem:one_sided_lip`(ii); corrected `mattner2024` Lem 4.5 attribution (one-sided remainder bound via Lem 4.5 + proof of Thm 3.2); added 2-line self-contained proof of $\kappa_1(Y_r, Z) = \Theta(r^4)$ and pure analytic proof $C_{\mathrm{gc},1} < 4.82 < 5 + 2\sqrt{2/\pi} < 6.60$ (with $C_{\mathrm{gauss}} \le C_{\mathrm{gc}} < 6.60$); disambiguated $\delta_b^{\mathrm{cf}}$, $D_j$, `"Lyapunov-dominated sub-block"`, and $|\mathcal{N}_b|+1 \le M_{\mathrm{blk}}+1$.
  - Mathematically refuted `gpt-6` `m1` on Sheppard's sign: midpoint rounding inflates variance $\Var(P_{h,\sigma}) = \sigma^2 + h^2/12 + O(h^4)$ (verified by Euler–Maclaurin and 50-digit `mpmath`), confirming our $\sigma_h^2 = 1/k - h^2/12 + O(h^4)$ is exact.

## 2026-12-30 — Venue Switch to ALEA (IMPA) & Official Template Packaging

- **Reason for switch:** Springer Nature / SNAPP submission portal remained offline following the 2026-12-24 cybersecurity incident; author decided to submit first to **ALEA — Latin American Journal of Probability and Mathematical Statistics** (IMPA, affiliated with IMS; Diamond OA CC BY 4.0; submitted via IMS EJMS at `https://www.e-publications.org/ims/submission/`).
- **Packaging completed (`/data/publicPapers/2026-rotar-kblock-phase-transition/submission/ALEA/`):**
  - Downloaded official `alea_template.zip` (`amsart.cls`, `alea3.bst`, `logo.pdf`) from `https://alea.impa.br/articles/templates/alea_template.zip`, keeping exact `1in` margins and `11pt` font size untouched as required by ALEA.
  - Converted all 39 citations to idiomatic `natbib` author-year style (`\cite` = `\citet`, `\citep`, `\citealp`), preserved verified DOIs for all 19 references via `alea3.bst`, and retained full UFM Notice `2165/TB-ĐHTCM` author/affiliation/ORCID/funding metadata and AI disclosure.
  - Compiled `alea_manuscript.pdf` cleanly (`25 pages`, `0 errors`, `0 overfull hbox`, `0 undefined refs/cites`), added exact `\section*{Statement on AI use}` immediately before `References` matching the EJMS AI Usage Declaration verbatim, prepared `cover_letter_alea.txt`, and bundled `alea_2026-rotar-kblock-phase-transition_source.zip` for post-acceptance dispatch to `alea@impa.br`.
  - Removed obsolete `submission/JTP/` directory and updated `submission/README_SUBMISSION.md` and `docs/checklist.md` (`H2`). Source manuscript in `Math_harness` (`hash = 863f5e0e992ae258`) remained untouched.
- **Submitted (`H5` confirmed 2026-12-30):** Manuscript formally submitted via IMS EJMS (`https://www.e-publications.org/ims/submission/ALEA/`) with **Manuscript ID `ALEA2612-029`** (Editor: Víctor Rivero). Awaiting peer review (`H6`); arXiv preprint (`H4`) and public reproducibility release (`H3`) remain available to post next.
