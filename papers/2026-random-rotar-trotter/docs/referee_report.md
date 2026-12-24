<!-- manuscript-hash: 8857e398a19c2589 -->
<!-- referee-stamped-at: 2026-12-18T03:19:32+00:00 -->
<!-- referee-models: A=gemini-pro,B=gemini-flash,C=gemini-pro-blind-lean,Editor=gemini-pro,Blind=gemini-pro -->
<!-- referee-claims: {"lem:equiv_char": "ac2115fa5ee1", "lem:ibp_trotter": "60ca6ae41743", "lem:rotar_global_bound": "ad4e93c4df66", "lem:smoothing": "423c758277bd", "prop:lower_bounds": "ab9db3aeb9d5", "prop:proximity_separation": "337a546f910b", "thm:anscombe_rotar": "b742a191cf86", "thm:kolmogorov_wasserstein_rates": "4bf7d31e552c", "thm:trotter_rate": "7d5533ec4f09"} -->
# Adversarial Referee Report (Round 3 — MSTA Revision & HARNESS v3 Audit)

- **Paper:** *Non-asymptotic bounds for the random Rotar central limit theorem via Trotter operators* (`2026-random-rotar-trotter`)
- **Audit Date:** 2026-12-16
- **Review Panel:** Isolated multi-perspective subagents (`Referee A = pro`, `Referee B = flash`, `Referee C / Blind Lean Back-Translator = pro`, `Editor = pro`, `Blind Proof Reconstructor = pro`)

## Overall Verdict

**Accept** (Post-Revision; initial Round-3 verdicts were `Minor Revision` across Referee A, Referee B, and Editor with `0` Major mathematical flaws in the manuscript and `1` Major verification-script assertion gap, all resolved and re-verified below).

## Editor Assessment

- **MSTA Preliminary Evaluation (`docs/journal_referee_round1.md`):**
  - **`E1-1` (Role of $|F_j - \Phi_j|$ proximity vs. Lemma 3.1):** **PASSES.** Remark 3.2 (`rem:role_of_proximity`), reinforced in the Abstract and Section 1, gives a mathematically exact and convincing division of labor: Lemma 3.1 (`lem:rotar_global_bound`) is strictly auxiliary (providing the bulk $L^1$-budget $\sum_j \sigma_j^2 / B_m^2 = 1$ in Lemma 3.3 and Lemma 3.4(a), where smallness comes from $\varepsilon$ or $\omega(g''; \varepsilon)$, plus integrability of~\eqref{eq:ibp_exact}), whereas Lemma 3.4(b)--(c), Theorem 3.5, and Theorem 3.7 retain the exact difference $|F_j(u) - \Phi_j(u)|$ throughout. Replacing $|F_j - \Phi_j|$ by a tail sum forces Lindeberg's and Feller's conditions (since $\int_{\varepsilon B_m/2}^{|x|} u\,du \ge \frac{3}{8}x^2$ on $\{|x| > \varepsilon B_m\}$), whereas an exact Gaussian summand contributes $0$ to $\mathcal{R}_m(\varepsilon), \kappa_m, \rho_j^*$ even when $\sigma_j^2 / B_m^2 \to 1$.
  - **`E1-2` (Condensed formula-free abstract):** **PASSES.** Rewritten to ~128 words of plain, formula-free prose (`0` math delimiters/symbols); dangling participle flagged by Editor fixed.
  - **`E1-3` (Length $\le 25$ pages):** **PASSES.** Shortened from 27 pages to **20 pages** (`amsart` 11pt, `Errors: 0 | Undef citations: 0 | Undef refs: 0 | Overfull hbox: 0`) with full measure-theoretic rigor intact.
- **Novelty & Positioning:** No overclaiming between abstract, introduction, and proved theorems; accurate positioning relative to Rotar (1975, 1997), Hung (2023a, 2023b), Formanov et al. (2022), and Gut (2009).

## Major Issues

- **Mathematical Major Issues:** None (`0`).
- **`[Major-B1]` Verification-code assertion gap in `code/python/verify_symbolic.py` (Resolved):**
  - *Diagnosis (Referee B):* `verify_cutoff_polynomials()` lacked `assert` checks for $\psi_7$'s exact SymPy critical points and Gaussian-smoothing derivative bounds, and `verify_nonclassical_random_rotar_example()` had no `assert` statements.
  - *Resolution:* Upgraded `verify_symbolic.py` with exact SymPy critical-point proofs (`35/16`, `84*sqrt(5)/25 < 7.514`, `105/2`), Gaussian-smoothing derivative checks, Rademacher smoothing inequality checks for~\eqref{eq:smooth_kolm}--\eqref{eq:smooth_wass}, infinite-domain integration `(-np.inf, np.inf)` for $t(3)/\sqrt{3}$, and hard assertions for Example 3.12 (`feller_ratio == 0.5`, monotonic $\kappa$ decay, `KS_emp <= 4.12 * E[kappa_ub]^(1/4)`), verified via `run_py_check.py`.

## Minor Issues & Typos (All Resolved)

1. **`[Minor-A1]` False intermediate constant in Appendix A.1 (`05_appendix.tex`):** Corrected `4(A_1/3)^{1/4}(2\pi)^{-3/8}` (which evaluated to `3.79 > 2.19`) to the exact expression `\frac{4}{3}(3A_1)^{1/4}(2\pi)^{-3/8} \approx 2.1891 < 2.19`.
2. **`[Minor-A2 / Blind]` Variance-deficit step and auxiliary independence in `prop:lower_bounds`(a) (`04_proofs.tex`):** Declared auxiliary i.i.d.\ $\mathcal{N}(0,1)$ sequence $(X_i^*)$ independent of $(X_i)$ and added the explicit $O(m^{-1})$ comparison between $\widetilde{W}_{m,j} \stackrel{d}{=} \sqrt{1-1/m}\,X^*$ and $X^*$.
3. **`[Minor-A3]` Quantifier slip in Proof of `lem:equiv_char` (`04_proofs.tex`):** Replaced fixed $\varepsilon$ by arbitrary $\eta > 0$ when proving $\limsup \EE[r_{\nu_n}] \le \eta^2 \implies \EE[r_{\nu_n}] \to 0$.
4. **`[Minor-A4 / B2 / Ed1 / Blind]` Circular notation `\Lambda_{\nu_n} := \EE[\Lambda_{\nu_n}]` (`03_main_results.tex`, `04_proofs.tex`, `05_appendix.tex`, `docs/notation.md`):** Renamed the random-index expectation consistently to `\Lambda_{\nu_n}^{\mathrm{rand}} := \EE[\Lambda_{\nu_n}]` (matching `\mathcal{R}_{\nu_n}^{\mathrm{rand}}` and `\kappa_{\nu_n}^{\mathrm{rand}}`) and restated $\rho_j^* < \infty$ explicitly in Theorem 3.7(b).
5. **`[Minor-A5 / B4]` Expanded `docs/hypotheses.md` Table B and verification script coverage:** Added inline ablation rows and Python counterexamples for `thm:anscombe_rotar` ($B_m \to \infty$, $\kappa_m \to 0$, $\PP(\tau>0)=1$), `lem:ibp_trotter` ($\EE[X]=0$), `lem:smoothing` ($\EE|W|<\infty$), and `prop:lower_bounds` ($\EE[X_1^3]\ne 0$, $\EE[X_1^4]<\infty$), plus explicit assertions for `X_1=X_2~N(0,1)`, `lem:ibp_trotter`(a), and `h_crit` threshold `0.059`, removing unused `cdf_r`.
6. **`[Minor-A6]` Portmanteau / tightness phrasing (`04_proofs.tex`):** Clarified bounded uniform approximation of $h\tilde{\chi}_R$ on $\RR$ in Theorem 3.5 and explicit tightness via $\chi_R \in C_c^\infty(\RR) \subset C_B^1(\RR)$ in Theorem 3.10.
7. **`[Minor-B3 / Ed2 / Ed3 / Ed4]` Clarity & notation polish:** Removed undefined `$H_t' \Delta_Y$` from `rem:role_of_proximity` and added the explicit $\int_{\varepsilon B_m/2}^{|x|} u\,du \ge \frac{3}{8}x^2$ Lindeberg-collapse step; fixed `"dimensionless weight $B_m^{-2}$"` $\to$ `"dimensionally consistent weight $B_m^{-2}$"` in `02_setup.tex`; fixed `\psi_{7,h}'''` $\to$ `f_{0,h}'''` and noted concavity of $t^{1/4}, t^{1/3}$ in `rem:sharpness_tradeoff`; added title to `rem:anscombe_scope`; defined $\mathcal{F}_m := \sigma(X_1,\dots,X_m)$ in `ex:stopping_time`; restored `"For $n \ge 4$,"` in `ex:sparse_random`(iii); included `lem:rotar_global_bound` and `lem:ibp_trotter` in `rem:nonasymptotic_scope`.
8. **`[Lean Back-Translation / Referee C]` Unused `stdSum_tendsto` field in `RotarSetup` (`Definitions.lean`):** Blind Lean-to-English back-translation caught that `Definitions.lean` still carried an unused `stdSum_tendsto` ($B_m \to \infty$) field contradicting `rem:nonasymptotic_scope`. Removed `stdSum_tendsto`, pinned all 6 `-- claim-hash:` annotations in `Statements.lean`, and re-verified zero-`sorry` Lean build (`6483 jobs`, `[propext, Classical.choice, Quot.sound]`).

## Blind Proof Reconstruction

An isolated subagent reading **only** `02_setup.tex` and `03_main_results.tex` (with zero access to `04_proofs.tex` or `05_appendix.tex`) reconstructed complete proofs of:
- **Proposition 3.9 (`prop:lower_bounds`(a)--(b)):** Independently confirmed $\EE[f'''(X^*)] = -3\sqrt{2}/16 \ne 0$, the $O(m^{-1})$ variance-deficit term between $\widetilde{W}_{m,j}$ and $X^*$ (prompting `[Minor-A2]`), and the three-region Gaussian-surgery asymptotics $\kappa_1(X_r) = \Theta(r^3)$, $\Delta(X_r, Z) = \Theta(r)$, $W_1(X_r, Z) = \Theta(r^2)$.
- **Theorem 3.10 (`thm:anscombe_rotar`):** Independently identified the two critical sticking points—(1) empty variance-clock grid cells $\mathcal{J}_n(r) = \emptyset$ for non-Feller geometric variance sums (resolved via continuity points $t_r$ and active set $\mathcal{R}_+$) and (2) $R \asymp \delta^{-1}$ summation blowup when $E_r \in \sigma(\mathcal{F}_\infty, \mathcal{G})$ is not independent of $M_{n,r}$ (resolved via finite-horizon cylinder approximation $A_{r,k} \in \sigma(\mathcal{F}_k, \mathcal{G})$). Both match `04_proofs.tex`.
- **Theorem 3.5 (`thm:trotter_rate`) & Role of Lemma 3.1:** Independently verified that Theorem 3.5(b)--(c) preserve $|F_j - \Phi_j|$ globally without invoking Lemma 3.1 on the quantitative integrals, while Theorem 3.5(a) preserves $|F_j - \Phi_j|$ in the tails and uses Lemma 3.1 only in the bulk $|u| \le \varepsilon B_m$ with coefficient $\omega(f'';\varepsilon)\cdot 1$.

## Round 4 Follow-Up Audit (2026-12-18 — MSTA Resubmission Polish)

An independent adversarial math referee subagent audited the new **Proposition 3.2** (`prop:proximity_separation`), its proof, and all resubmission edits (93-word formula-free abstract, upfront Introduction paragraph, Lemma 3.1 rename to *Bulk variance budget*, cross-references `Lemmas 3.1, 3.3, 3.4, and 3.6`, Proposition 3.9(b) $W_1$ proof, Remark 3.11 formula, and tone on Hung 2023):
- **Major Issues:** None (`0`). All constants ($\frac{3}{8}$, $\frac{1}{2}$, $\frac{r^2}{\sqrt{2\pi}}$, $\frac{\sqrt{2}-1}{2\sqrt{2\pi}} \approx 0.0826$), lower semicontinuity of $x^2 \mathbf{1}_{\{|x| > \sqrt{2}\varepsilon\}}$, and non-Feller separation bounds verified exact.
- **Minor Issues Identified & Resolved (4/4):**
  1. Combined negative and positive tails via $(1-F_Y(u)) + F_Y(-u) = \mathbb{P}(|Y| > u)$ a.e. before applying Tonelli's theorem with $u\mathbf{1}_{\{a < u < |x|\}}$ in Proof of Proposition 3.2(a) (`04_proofs.tex`).
  2. Explicitly referenced $\Phi_j$ and $X_j^*$ from Assumption 2 in Proposition 3.2 and removed forward use of undefined $\rho_j^*$ (`03_main_results.tex`).
  3. Replaced "tail functionals" with "Rotar functionals" when referring to $(\mathcal{R}_m(\varepsilon), \kappa_m, \rho_j^*)$ (`01_intro.tex`, `03_main_results.tex`).
  4. Updated Section 4.1 title to *"Proofs of the foundational Rotar results"* (`04_proofs.tex`).
