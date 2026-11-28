# Adversarial Referee Report — 2026-random-rotar-trotter

**Manuscript:** *Trotter-Operator Proof and Convergence Rates for the Random Rotar Central Limit Theorem*  
**Date:** 2026-11-28  
**Reviewers:** Referee A (Proof Rigor), Referee B (Assumptions & Counterexamples), Referee C (Notation, Citations & Lean Sync)

## 1. Overall Verdict

**Accept (Revised)** — Both Major issues and all Minor/Typo items raised by Referees A, B, and C have been resolved in the revised manuscript (`manuscript/sections/01_intro.tex`–`04_proofs.tex`) and `docs/proof_map.md`.

---

## 2. Major Issues

1. **[Major — Referee A] Factor-of-2 discrepancy in intermediate inequality of Lemma 2 (`manuscript/sections/04_proofs.tex`, lines 46–52)**
   - **Finding:** Bounding $|F_j(u) - \Phi_j(u)| \le \mathbb{P}(|X_j| \ge |u|) + \mathbb{P}(|X_j^*| \ge |u|)$ on the two-sided set $\{|u| > \varepsilon B_m\}$ yields $\int_{|u| > \varepsilon B_m} |u|\,\mathbb{P}(|X_j| \ge |u|)\,du = \mathbb{E}[(X_j^2 - \varepsilon^2 B_m^2)\mathbf{1}_{\{|X_j| > \varepsilon B_m\}}]$ (without a $1/2$ factor). While the final inequality with $1/2$ is true, the intermediate bound is slightly too loose to carry the $1/2$ factor.
   - **Fix:** Split $\{|u| > \varepsilon B_m\}$ into $u > \varepsilon B_m$ and $u < -\varepsilon B_m$ before applying Tonelli's theorem on each half-line; each half contributes $\frac{1}{2}\mathbb{E}[X_j^2 \mathbf{1}_{\{\pm X_j > \varepsilon B_m\}}]$, preserving the exact $1/2$ factor.

2. **[Major — Referee A] Unjustified appeal to the Portmanteau theorem on $C_c^\infty(\mathbb{R})$ (`manuscript/sections/04_proofs.tex`, line 153)**
   - **Finding:** Convergence $\mathbb{E}[f(S_{\nu_n}/B_{\nu_n})] \to \mathbb{E}[f(X^*)]$ for all $f \in C_c^\infty(\mathbb{R})$ gives vague convergence, not directly weak convergence, unless tightness (no mass escaping to $\pm\infty$) or $C_b(\mathbb{R})$ / cutoff convergence is shown.
   - **Fix:** Explicitly deduce tightness from $\mathbb{P}(X^* \in [-R, R]) > 1 - \varepsilon$ using a smooth bump $\chi_R \in C_c^\infty(\mathbb{R})$ with $\mathbf{1}_{[-R, R]} \le \chi_R \le \mathbf{1}_{[-2R, 2R]}$ (or deduce weak convergence directly via the $C_B^3(\mathbb{R})$ cutoffs $f_{x,h}, \tilde{f}_{x,h}$ of Lemma 4).

---

## 3. Minor Issues & Notation Discrepancies

1. **[Minor — Referee A & B] Algebraic typo in Theorem 2(a) display (`04_proofs.tex`, line 196) and $\kappa = 0$ boundary case**
   - Displayed intermediate substitution printed $(3 A_1 / \sqrt{2\pi})$ instead of $(3 A_1 \sqrt{2\pi})$, though the stated numerical bound $2.19\,\kappa^{1/4}$ ($2.1891$) is exact for $h_* = (3 A_1 \sqrt{2\pi}\,\kappa)^{1/4}$. Also explicitly handle $\kappa = 0$ by letting $h \to 0^+$.
2. **[Minor — Referee A] Unbounded test function $g_h$ wording in Theorem 2(b) (`04_proofs.tex`, line 207)**
   - Clarify why Lemma 3(c) and Theorem 1(c) extend to $g_h \notin C_B^3(\mathbb{R})$ using $|g_h(y)| \le |y| + h\sqrt{2/\pi}$, $g_h', g_h'', g_h''' \in C_B(\mathbb{R})$, and $\mathbb{E}|S_{\nu_n}/B_{\nu_n}| \le 1 < \infty$.
3. **[Minor — Referee A] Justification for $g_h'(y) = \mathbb{E}[g'(y + h X^*)]$ in Lemma 4 (`04_proofs.tex`, lines 181–182)**
   - Justify $g_h'(y) = \mathbb{E}[g'(y + h X^*)]$ via difference quotients and DCT (using Rademacher's theorem and the Lebesgue density of $h X^*$).
4. **[Minor — Referee A] Missing intermediate step for Gaussian tail vanishing in Lemma 2 (`04_proofs.tex`, line 59)**
   - Add one line bridging $\mathbb{E}[r_{\nu_n}] \to 0$ to $\mathbb{E}[\psi_\varepsilon(r_{\nu_n})] \to 0$ via Markov's inequality and bounded convergence in probability.
5. **[Minor — Referee A] Example 1 at $n = 1$ and tight-rate threshold (`01_intro.tex` line 23; `03_main_results.tex` lines 155–160)**
   - Restrict the exact random Feller ratio $= 1/2$ claim in Example 1 to $n \ge 2$ (since $\mathbb{P}(\nu_1 = 1) = e^{-1} > 0$), and note that~\eqref{eq:kolm_kappa_tight} holds for all sufficiently large $n$ while~\eqref{eq:kolm_kappa} holds for all $n \ge 1$.
6. **[Minor — Referee A & B] Redundant hypotheses remark (`02_setup.tex`) and Fubini note (`04_proofs.tex`)**
   - Add a remark noting that $\nu_n \xrightarrow{p} \infty$ and independence from $(X_j^*)$ are not required in Theorems 1–2 themselves (only independence from $(X_j)$ is used, while $\nu_n \xrightarrow{p} \infty$ is used to deduce $\kappa_{\nu_n}^{\mathrm{rand}} \to 0$ from $\kappa_m \to 0$ as in Example 1).
7. **[Minor — Referee C] Lean 4 Tier 1 sync and residual overfull hboxes (`manuscript/main.log`, `docs/proof_map.md`)**
   - `build_latex.py` reported 21 minor overfull hboxes in `amsart`, and `Statements.lean` was still a placeholder stub (`sorry=0` empty namespace). Populate Tier 1 declarations in `Definitions.lean` / `Statements.lean` (or keep `proof_map.md` synced) and break remaining wide lines.
8. **[Typo — Referee A] Undefined $\phi_{\sqrt{1-\delta_j^2}}$ notation (`04_proofs.tex`, line 219)**
   - Define $\phi_\sigma(u) := \sigma^{-1}\phi(u/\sigma)$ explicitly.

---

## 4. Verification Summary

- **`check_citations.py`:** PASSED (`13` BibTeX entries, `13` cited keys, `0` undefined citations).
- **`build_latex.py`:** PASSED (`Errors: 0`, `Undef citations: 0`, `Undef refs: 0`).
- **Referee B Python Stress Tests (`referee_b_audit.py`):**
  - All constants in Lemma 4 and Theorem 2 verified (`||\psi_7'||_\infty = 2.1875`, `||\psi_7''||_\infty = 7.513188`, `||\psi_7'''||_\infty = 52.5`, `C_1 \approx 2.1891 < 2.19`, `C_{1,\mathrm{uncond}} \approx 4.1154 < 4.12`, `C_2 \approx 1.9938 \le 2.00`, `C_3 \approx 2.0262 \le 2.03`).
  - Lemma 1 verified across Rademacher, extreme asymmetric Bernoulli, shifted Poisson(0.1), $t(3)/\sqrt{3}$, and symmetric Lomax ($\alpha = 2.5$).
  - Lemma 3 integration-by-parts identity verified to machine precision (`diff = 2.776e-16`) on asymmetric discrete distribution.
  - Theorem 2 bounds verified on degenerate $\nu_n = 1$ ($n = 1$) across asymmetric Bernoulli, $t(3)/\sqrt{3}$, and Rademacher.
- **`lean_audit.py --build`:** PASSED (`5303 jobs`, `Total sorry: 0`).
