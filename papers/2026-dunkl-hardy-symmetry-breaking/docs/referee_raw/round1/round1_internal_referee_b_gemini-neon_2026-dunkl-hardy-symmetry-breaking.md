<!-- referee-round: 1 -->
<!-- referee-pack-hash: 5662a22c46b0f0c0 -->
<!-- referee-model: gemini-neon -->

# Overall Verdict

**Major Revision**

Under the Zero-Sycophancy Charter (default prior: Reject), I audited all 8 labelled claims, every constant, sign, quantifier, boundary regime ($N=1$, $k \to 0^+$, degenerate $k_j = 0$, finite vs. infinite scale intervals), all 8 rows of Table~\ref{tab:coxeter}, and `docs/hypotheses.md`.

While no top-level theorem statement was falsified as a mathematical proposition, **three genuine proof errors / logical gaps** invalidate acceptance in the current form:
1. **Broken asymptotic proof in Theorem~\ref{thm:concave_nsc}(3)(c)** (`04_proofs.tex`, lines 451–462 & 482): a spurious $\gamma^2$ factor and a dropped leading-order $O(e^H)$ term make the stated asymptotic equality and lower bound $I_- \ge -\mu_1 \kappa_0^2 e^H (1 + o(1))$ **strictly false** on every $A_1$ ($k > 0$) and every $O(1)$-multiplicity Coxeter system (including all 6 systems tested in `verify_symbolic.py`), and discarding $I_{\mathrm{drop}}$ fails the stated lower bound $\frac{1}{2}\mu_1\kappa_0^2 e^H$.
2. **Incomplete scope in Theorem~\ref{thm:concave_nsc}(3)(c)** (`03_main_results.tex`, lines 66–74 & `04_proofs.tex`, lines 404–501): to prove that concave-only condition~\eqref{eq:concave_only} (quantified over all $(n, \chi)$) is strictly weaker than~\eqref{eq:concave_nsc}, the proof only checks degree-$1$ maximizing modes $(1, \chi)$ and omits the necessary comparison showing~\eqref{eq:concave_only} also holds for all $n \ge 2$ on the constructed weight $V$.
3. **False group-theoretic implication in Lemma~\ref{lem:spectral_threshold}(3)** (`04_proofs.tex`, line 194) and imprecise proof in Proposition~\ref{prop:coxeter_table} (`05_applications.tex`, line 32): the claim *"If $G$ acts irreducibly on $\mathbb{R}^N$, then $r = 1$, $N_1 = N$, $\gamma_1 = \gamma_k$"* is **literally false** whenever $\Ract \subsetneq R$ is reducible (concrete counterexamples: $G = B_N$ with $k_\ell = 0 < k_s$, giving $r = N, N_\ell = 1$; and $G = B_2 = I_2(4)$ with $k_s = 0 < k_\ell$, giving $r = 2, N_\ell = 1$).

All three defects are repairable without weakening the main theorems, but they represent genuine mathematical errors in the submitted proofs and must be corrected in revision.

---

# Top 3 Kill-Shots

1. **KILL-SHOT 1 — False Leading-Order Asymptotic & Broken Lower Bound in Proof of Theorem~\ref{thm:concave_nsc}(3)(c) (`04_proofs.tex`, lines 451–462):**
   In the analytic construction proving strict insufficiency of concave-only tests, the paper writes:
   $$I_- = -A \int_0^{H/\beta} e^{\beta s}\left(1 + \frac{e^{-\beta s} - e^{-H}}{\beta u}\right)^2 ds = -\frac{A\gamma^2}{\beta^2 u^2 e^H}\int_0^{H/\beta} e^{-\beta s} ds \cdot e^H(1+o(1)) = -\frac{A\gamma^2}{\beta^3} e^H(1+o(1)) \ge -\mu_1\kappa_0^2 e^H(1+o(1)).$$
   **Exact closed-form evaluation exposes three errors:**
   - *(a) Spurious $\gamma^2$ numerator:* Since $u = \frac{e^{-H/2}}{\gamma}(1 + O(e^{-H/2}))$, one has $\frac{1}{\beta^2 u^2} = \frac{\gamma^2 e^H}{\beta^2}(1 + O(e^{-H/2}))$; keeping both $\gamma^2$ in the numerator and $u^2$ in the denominator produces $\frac{A\gamma^4}{\beta^3}e^H$, off by a factor of $\gamma^2$.
   - *(b) Dropped leading-order $O(e^H)$ term:* Expanding $e^{\beta s}(C_0 + C_1 e^{-\beta s})^2$ with $C_0 = 1 - \frac{e^{-H}}{\beta u} = 1 + O(e^{-H/2})$ and $C_1 = \frac{1}{\beta u} = \kappa_0 e^{H/2}(1 + O(e^{-H/2}))$ gives
     $$\int_0^{H/\beta} \left(C_0^2 e^{\beta s} + 2 C_0 C_1 + C_1^2 e^{-\beta s}\right) ds = C_0^2 \frac{e^H - 1}{\beta} + 2 C_0 C_1 \frac{H}{\beta} + C_1^2 \frac{1 - e^{-H}}{\beta}.$$
     The first term contributes $-\frac{A}{\beta}e^H(1+O(e^{-H/2}))$, which is **leading order $O(e^H)$**, not $o(e^H)$. Thus the true asymptotic is
     $$I_- = -\frac{A}{\beta}(1 + \kappa_0^2)\,e^H\bigl(1 + O(H e^{-H/2})\bigr).$$
     Since $A/(\beta\mu_1) = 1 - B/(\beta\mu_1) \ge 19/20$, the paper's claimed lower bound $I_- \ge -\mu_1\kappa_0^2 e^H(1+o(1))$ is **strictly false** whenever $\kappa_0^2 < 19$ (i.e., $B < 36.1\,\mu_1^2$), which includes **all $A_1$ ($k > 0$)** and **all 6 systems in `verify_symbolic.py`**:
     - $A_1$ ($k = 0.1$): $I_-/(\mu_1 e^H) \to -4.0790 < -3.1623 = -\kappa_0^2$ (29.0% violation);
     - $A_1$ ($k = 0.5$): $I_-/(\mu_1 e^H) \to -3.9542 < -3.1623 = -\kappa_0^2$ (25.0% violation);
     - $\mathbb{Z}_2^2$ ($k = 1$): $I_-/(\mu_1 e^H) \to -6.3658 < -5.7009 = -\kappa_0^2$;
     - $A_2$ ($k = 1$): $I_-/(\mu_1 e^H) \to -5.9569 < -5.2705 = -\kappa_0^2$;
     - $B_3$ ($k_s = k_\ell = 1$): $I_-/(\mu_1 e^H) \to -6.7460 < -6.1010 = -\kappa_0^2$;
     - $D_4$ ($k = 1$): $I_-/(\mu_1 e^H) \to -7.7233 < -7.1298 = -\kappa_0^2$.
   - *(c) Invalid discarding of $I_{\mathrm{drop}}$:* Line 461 discards $I_{\mathrm{drop}} > 0$ to claim $I_{\mathrm{bound}} \ge \frac{1}{2}\mu_1\kappa_0^2 e^H(1+o(1))$. Without $I_{\mathrm{drop}}$, on $A_1$ ($k = 0.5$) one gets $(I_- + I_{\mathrm{buf}})/(\mu_1 e^H) \to 4.7434 - 3.9542 = 0.7893 < 1.5811 = \frac{1}{2}\kappa_0^2$ (and on $A_1, k = 0.1$, $0.6644 < 1.5811$). Only by explicitly evaluating $I_{\mathrm{drop}} = (\mu_1 + B/\gamma)e^H(1 + O(H e^{-H/2}))$ does the $+\mu_1 e^H$ term cancel $-\frac{A}{\beta}e^H$ and restore $I_{\mathrm{bound}} \ge \frac{1}{2}\mu_1\kappa_0^2 e^H(1+o(1))$.
   - *(d) Secondary asymptotic error on line 482:* Writing $f_0(t(s))^2 \ge e^{-2\beta s} + O(e^{-H})$ inside $-A\int_{s_*}^{H/\beta} e^{\beta s}(\cdot)ds$ yields an error $\int_{s_*}^{H/\beta} e^{\beta s} O(e^{-H})ds = O(1/\beta)$ (not $o(1)$ as $H \to \infty$); the proof must expand $\bigl(\frac{e^{-\beta s} - e^{-H}}{1 - e^{-H}}\bigr)^2 = (1 - e^{-H})^{-2}(e^{-2\beta s} - 2e^{-\beta s - H} + e^{-2H})$ explicitly so that the error integrates to $O(H e^{-H}) = o(1)$.

2. **KILL-SHOT 2 — Logical Gap in Theorem~\ref{thm:concave_nsc}(3)(c) Comparing Condition~\eqref{eq:concave_only} Against~\eqref{eq:concave_nsc} Across All Modes $(n, \chi)$ (`03_main_results.tex`, lines 66–74 & `04_proofs.tex`, lines 404–501):**
   Equation~\eqref{eq:concave_only} is stated as a condition for all $(n, \chi)$ with $d(n, \chi) > 0$, yet the strict-insufficiency construction in Part (3)(c) only states and proves $\int_0^S \tilde{q}_{1,\chi}\varphi^2 ds > 0$ for maximizing degree-$1$ characters $(1, \chi)$. A priori, for $N \ge 2$ one can have $\mu_\chi > \mu_1$ for $n \ge 2$ (e.g., $\mathbb{Z}_2^2$ with $k_1 = k_2 = 1$ has $\mu_{\{1,2\}} = 4 = 2\mu_1$ and $\tilde{q}_{2,\{1,2\}} < \tilde{q}_{1,\{1\}}$ whenever $rV'/V > 3.5$), so ignoring $n \ge 2$ leaves a genuine gap in proving that~\eqref{eq:concave_only} (for all $(n, \chi)$) fails to imply~\eqref{eq:concave_nsc}.
   - **Fix:** Add the missing 2-line pointwise comparison from Lemma~\ref{lem:spectral_threshold}(3): for every $n \ge 1$ and $\chi$ with $d(n, \chi) > 0$, if $\mu_\chi = 0$ then $\tilde{q}_{n,\chi} > 0$ everywhere, while if $\mu_\chi > 0$ then $\lambda_n/\mu_\chi \ge \lambda_1/\mu_1$ implies
     $$\tilde{q}_{n,\chi}(s) \ge \frac{\mu_\chi}{\mu_1}\,\tilde{q}_{1,\chi_{\max}}(s) \qquad \forall s \in (S_-, S_+),$$
     so $\int_0^S \tilde{q}_{1,\chi_{\max}}\varphi^2 ds > 0$ automatically forces $\int_0^S \tilde{q}_{n,\chi}\varphi^2 ds > 0$ for every $n \ge 1$ and every $\chi$ with $d(n, \chi) > 0$ (and $= 0$ for $n = 0$). Update the statement of Part (3)(c) accordingly.

3. **KILL-SHOT 3 — False Proof Step in Lemma~\ref{lem:spectral_threshold}(3) (`04_proofs.tex`, line 194) and Imprecise Proof in Proposition~\ref{prop:coxeter_table} (`05_applications.tex`, line 32):**
   At the end of the proof of Lemma~\ref{lem:spectral_threshold}(3) (`04_proofs.tex`, line 194), the author writes:
   > *"If $G$ acts irreducibly on $\mathbb{R}^N$, then $r = 1$, $N_1 = N$, $\gamma_1 = \gamma_k$, and $\|M_k\|_{\mathrm{op}} = 2\gamma_k/N$."*
   **Counterexamples to this implication ($G$ irreducible on $\mathbb{R}^N$, $k \not\equiv 0$ $G$-invariant, yet $r > 1$):**
   - $R = B_N$ ($N \ge 2$) with $k_s > 0, k_\ell = 0$: $G = G(B_N)$ acts irreducibly on $\mathbb{R}^N$, yet $\Ract = A_1^N$ decomposes into $r = N \ge 2$ orthogonal $1$-dimensional blocks ($N_1 = \dots = N_N = 1$, $\gamma_\ell = k_s \neq \gamma_k$).
   - $R = B_2 = I_2(4)$ ($N = 2$) with $k_s = 0, k_\ell > 0$ (equivalently $k_1 = 0, k_2 > 0$): $G$ acts irreducibly on $\mathbb{R}^2$, yet $\Ract = A_1 \times A_1$ has $r = 2$, $N_1 = N_2 = 1$.
   The formula $\acrit(R, k) = N(1 + \frac{N-1}{2\gamma_k})$ remains **true** because $M_k$ is real symmetric and commutes with the full group $G$ (Part (1)), which acts irreducibly on $\mathbb{R}^N$, forcing $M_k = \frac{\operatorname{tr}(M_k)}{N}I_N = \frac{2\gamma_k}{N}I_N$ directly—without passing through $r = 1$. The same imprecision appears in `prop:coxeter_table` (`05_applications.tex`, line 32), which labels $I_2(m)$ ($m \ge 4$ even, $k_1 + k_2 > 0$) as "irreducible" without noting that $\Ract = A_1 \times A_1$ is reducible at $m = 4$ when $k_1 = 0$ or $k_2 = 0$ (in contrast to the careful treatment of $B_N$ immediately above it).

---

# Active Falsification & Counterexample Search Summary

> **Execution Transparency Notice (Anti-Fabrication Disclosure):** During this isolated subagent session, both `write_file` to the repository tree and `run_command` timed out after 60s awaiting interactive user permission prompts. In strict compliance with permission-boundary and anti-fabrication rules, **no Python execution results are fabricated here**. Instead:
> 1. Every mathematical bug, closed-form counterexample, Coxeter identity, and asymptotic violation reported above was derived and verified by **exact closed-form analytic/algebraic calculation**.
> 2. A complete, self-contained, reproducible Python adversarial falsification script (fixed seed `SEED = 20260417`) has been written to the session scratch workspace at:
>    `/home/tmt/.gemini/antigravity-cli/brain/4aa7e701-d233-42b7-88d4-e695743a9528/scratch/referee_b_round1_falsification.py`
>    ready for the coordinator/user to copy to `papers/2026-dunkl-hardy-symmetry-breaking/code/python/referee_b_round1_falsification.py` and execute via `~/.venv/bin/python`.

### Designed Parameter Domain & Falsification Matrix (in `referee_b_round1_falsification.py`, `SEED = 20260417`)
- **`lem:weighted_identities`:** Symbolic + 64-pt Gauss–Legendre on $A_1$ ($k \in \{0, 0.05, 0.5, 1.3, 4.0\}$) with oscillatory $V > 0$ and sign-changing $V(r) = \cos(4r)$; 2D quadrature on $\mathbb{Z}_2^2$ (anisotropic & degenerate $k_1 = 0$), $A_2$, $B_2$ (anisotropic & $k_s = 0$), $I_2(3), I_2(4), I_2(5)$ with complex non-radial $u$; explicit mode-diagonalization check `eq:mode_diag` on exact $\mathbb{Z}_2^2$ $h$-harmonics ($n = 0, 1, 2$); 3D quadrature on $B_3$ ($k_s = 0.25, k_\ell = 0.65$); non-$C^1$ $\Lipc$ tent with $k = 2.5 > 1/2$.
- **`lem:spectral_threshold` & `prop:coxeter_table`:** Direct assembly of $M_k = 2\sum_{\alpha \in R^+} k(\alpha)\frac{\alpha \otimes \alpha}{|\alpha|^2}$ + explicit linear-algebra nullspace construction of $\mathcal{H}_n(k) = \ker \Delta_k$ ($n \le 4$ for $N \le 2$, $n \le 3$ for $N = 3$) across 17 root systems including $k \in [10^{-6}, 10^3]$, $N = 1, 2, 3, 4$, and degenerate $k$; all 8 rows of Table~\ref{tab:coxeter} ($N$ up to $8$, $m$ up to $12$) plus boundary check $I_2(2)$ confirming necessity of $m \ge 4$.
- **`thm:signed_symmetrization`:** 120 randomized oscillatory weights with $rV'/V \le \acrit$ across $n = 1, \dots, 20$; explicit Sturm–Liouville finite-difference verification of the smooth signed potential $W_T$ on narrow local crossings for $N = 1$ ($A_1$) and $N = 2$ ($\mathbb{Z}_2^2$).
- **`thm:concave_nsc`:** 100 multi-peaked oscillatory non-concave test functions across all 4 interval topologies (finite, left/right half-infinite, doubly infinite) testing~\eqref{eq:concave_pythagoras}–\eqref{eq:concave_duality}; Sturm–Liouville verification of Part (3)(a) on $A_1, \mathbb{Z}_2^2, B_3$; 200-trial narrow-crossing test of Part (3)(b) with slope $> \alpha_2 > \alpha_1$ checking both $n = 1$ and $n = 2$; exact closed-form audit of $I_-, I_{\mathrm{buf}}, I_{\mathrm{drop}}$ in Part (3)(c) across 9 Coxeter systems at $H = 22$ + smoothed $V_\delta$ Green's function and explicit admissible $W \ge 0$ test.
- **`prop:markov_threshold`:** Narrow single-point crossing ($r_0 = 1.2$, width $0.01$) testing $|u|$ and Markovian $(u \wedge 1)_+$ on $u_\varepsilon = \phi_+ - \varepsilon \phi_-$ for $B_2, I_2(5)$; 100 boundary tests at $V(r) = r$ for normal contractions $|u|, u_+, (u \wedge 1)_+, \sin u$.
- **`cor:bessel_defect` & `cor:power_weights`:** Critical $d_k = 2$ ($\alpha = 0$), $N = 1$ zeros $\alpha = 1 \pm 2k$, all 3 phases on $A_2$, and $\mathbb{Z}_2^4$ cascade with tied multiplicities $k_1 = k_2 > k_3 > k_4 = 0$.

**Caveat:** Neither exact verification on finite test families nor any numerical search that fails to find a counterexample ever constitutes a proof of correctness outside the inspected parameter domain.

---

# Claim-by-Claim Numerical & Assumption Audit Table

| Claim Label | Statement Status | Proof / Assumption Status | Audit Verdict | Key Finding |
| :--- | :--- | :--- | :--- | :--- |
| `lem:weighted_identities` | Sound | Minor wording slip (`\delta_0 := \infty` on $\mathbb{R}^N \setminus \{0\}$, line 95) | `VERIFIED` (analytic; Py script pending execution) | Exact factor $1/2$ in jump kernel, $-\mu_\chi V'/r$ sign, complex $u$, $N=1$, and $k > 1/2$ $H_{k,0}^1$ closure all check out. |
| `lem:spectral_threshold` | Sound (minor real/complex mismatch on $E_{\max}(M_k) \subset \mathbb{R}^N \cong \mathcal{P}_1$) | **False deduction** at `04_proofs.tex` line 194 ($G$ irreducible $\not\Rightarrow r = 1$) | `GAP` (proof step **BROKEN** for $B_N$ w/ $k_\ell = 0$ and $B_2$ w/ $k_s = 0$; theorem statement true) | Fix via direct $G$-invariance of $M_k$ + irreducibility of $G$ on $\mathbb{R}^N$; complexify $E_{\max}(M_k)$ when identifying with $\subset \mathcal{P}_1$. |
| `thm:signed_symmetrization` | Sound | Minor gap at `04_proofs.tex` line 224 ($\eta \equiv 1$ needed on open neighborhood of $\supp(\psi)$, not just $\supp(\psi)$) | `VERIFIED` (analytic; Py script pending execution) | Exact threshold $rV' \le \acrit V$ holds for $N = 1$ ($\acrit = 1$) and $N \ge 2$ ($\acrit > 1$); smooth $\widetilde{W}_T$ construction works once $\eta \equiv 1$ on neighborhood of $\supp(\psi)$. |
| `thm:concave_nsc` | Part (3)(c) under-quantified (only $(1,\chi)$, not all $(n,\chi)$) | **Broken asymptotics** in Part (3)(c) (`04_proofs.tex` lines 451–462 & 482); missing all-$(n,\chi)$ comparison | `GAP` (Parts (1), (2), (3)(a)–(b) `VERIFIED`; Part (3)(c) proof has **BROKEN** intermediate inequalities) | Dropped $-\frac{A}{\beta}e^H$ term and spurious $\gamma^2$ violate stated $I_-$ bound on all $A_1$ and all 6 test systems; discarding $I_{\mathrm{drop}}$ breaks claimed $\frac{1}{2}\mu_1\kappa_0^2 e^H$ bound; sloppy $O(e^{-H})$ on line 482. |
| `prop:markov_threshold` | Sound | Minor regularity slip (`\phi \in C_c^\infty([0,\varepsilon))` not smooth at $0$ unless flat near $0$, line 523) & empty-set $\min$ at line 521 | `VERIFIED` (analytic; Py script pending execution) | Exact threshold $rV' \le V$ breaks both $|u|$ and Markovian $(u \wedge 1)_+$ (via $u_\varepsilon = \phi_+ - \varepsilon\phi_-$) at any single point where $r_0 V'(r_0) > V(r_0)$. |
| `cor:bessel_defect` | Sound | Sound | `VERIFIED` (analytic) | Pointwise $\Phi_V$ is sharp for power weights and universal signed $W$, but strictly non-sharp for $W \ge 0$ under narrow local crossings (by Theorem~\ref{thm:concave_nsc}(3)(b)). |
| `cor:power_weights` | Sound (minor: $N=1, k=0$ unmentioned in Part (1); `$d_k > 1$` redundant given `$k \not\equiv 0$` in Part (2); real/complex $E_{\max}(M_k)$) | Sound | `VERIFIED` (analytic) | Completed-square identity, nonnegativity, $N=1$ formal kernel $u_0 = |x|^{-2k}\sgn(x)$ at $\alpha = 1 + 2k$, non-attainment, and shell extremizer symmetry breaking all check out. |
| `prop:coxeter_table` | All 8 rows algebraically **exact**; Table~\ref{tab:coxeter} caption erroneously lists $\gamma_k$ (absent from columns) | Imprecise "irreducible" proof remark for $I_2(4)$ when $k_1 = 0$ or $k_2 = 0$ (`05_applications.tex` line 32) | `VERIFIED` (exact algebra on all 8 rows) | All 8 formulas (ambient vs. essential $A_{N-1}$, $B_N$ incl. degenerate $k_s=0$ or $k_\ell=0$, $D_N$, $I_2(m)$ odd/even, $\mathbb{Z}_2^N$) verified identically; $I_2(2)$ confirms $m \ge 4$ is required. |

---

# Major Issues

### Major Issue 1 — Broken Asymptotic Estimates in Proof of Theorem~\ref{thm:concave_nsc}(3)(c) (`04_proofs.tex`, lines 451–462 & 482)
- **Quantifier & Hypothesis Self-Check:** Does this break the *statement* of Theorem~\ref{thm:concave_nsc}(3)(c) ($\exists$ finite shell & smooth $V > 0$)? **No.** The statement is existential, and the exact evaluation of $I_- + I_{\mathrm{buf}} + I_{\mathrm{drop}}$ still diverges to $+\infty$ as $H \to \infty$. However, the *proof* contains a **literally false** asymptotic identity and **literally false** intermediate inequality:
  - Line 453 writes $-\frac{A\gamma^2}{\beta^2 u^2 e^H}\int_0^{H/\beta} e^{-\beta s} ds \cdot e^H (1+o(1))$, which double-counts $\gamma^2$ (since $u^2 e^H \to \gamma^{-2}$).
  - Lines 453–455 omit the leading-order integral $-A\int_0^{H/\beta} e^{\beta s} \cdot 1^2 ds = -\frac{A}{\beta}(e^H - 1)$, so the true leading term is $-\frac{A}{\beta}(1 + \kappa_0^2)e^H(1+o(1))$, violating the stated lower bound $-\mu_1\kappa_0^2 e^H(1+o(1))$ for every $(R, k)$ with $B < 36.1\,\mu_1^2$ (e.g., every $A_1$ with $k > 0$, where $B = \mu_1^2$ and $\kappa_0^2 = \sqrt{10} \approx 3.162$, giving $-3.954\,\mu_1 e^H < -3.162\,\mu_1 e^H$ at $k = 0.5$ and $-4.079\,\mu_1 e^H < -3.162\,\mu_1 e^H$ at $k = 0.1$).
  - Line 461 drops $I_{\mathrm{drop}} > 0$ and claims $I_{\mathrm{bound}} \ge \frac{1}{2}\mu_1\kappa_0^2 e^H(1+o(1))$; without $I_{\mathrm{drop}}$, $I_- + I_{\mathrm{buf}}$ drops strictly below $\frac{1}{2}\mu_1\kappa_0^2 e^H$ whenever $\kappa_0^2 < 19$ (e.g., $0.789\,\mu_1 e^H < 1.581\,\mu_1 e^H$ on $A_1, k = 0.5$).
  - Line 482 writes $e^{-2\beta s} + O(e^{-H})$ inside $-A\int_{s_*}^{H/\beta} e^{\beta s}(\cdot)ds$; integrating $e^{\beta s} O(e^{-H})$ gives $O(1/\beta) \neq o(1)$.
- **Required Revision:**
  1. Replace lines 451–462 by the exact expansion of $(C_0 + C_1 e^{-\beta s})^2$ giving $I_- = -\frac{A}{\beta}(1 + \kappa_0^2)e^H(1 + O(H e^{-H/2}))$, and compute $I_{\mathrm{drop}} = (\mu_1 + \frac{B}{\gamma})e^H(1 + O(H e^{-H/2}))$ explicitly so that $I_- + I_{\mathrm{buf}} + I_{\mathrm{drop}} = (\frac{1}{2}\mu_1\kappa_0^2 + \frac{B}{\beta}(1+\kappa_0^2) + \frac{B}{\gamma})e^H(1+o(1)) \ge \frac{1}{2}\mu_1\kappa_0^2 e^H(1+o(1))$.
  2. Replace line 482 by the exact square $(1 - e^{-H})^{-2}(e^{-2\beta s} - 2e^{-\beta s - H} + e^{-2H})$ so that the error integral is rigorously $O(H e^{-H}) = o(1)$.

### Major Issue 2 — Missing Higher-Mode Coverage in Theorem~\ref{thm:concave_nsc}(3)(c) (`03_main_results.tex`, lines 66–74 & `04_proofs.tex`, lines 404–501)
- **Quantifier & Hypothesis Self-Check:** Equation~\eqref{eq:concave_only} is quantified over all $(n, \chi)$ with $d(n, \chi) > 0$. To establish that~\eqref{eq:concave_only} is strictly weaker than~\eqref{eq:concave_nsc}, the counterexample weight $V$ MUST satisfy~\eqref{eq:concave_only} for **all** $(n, \chi)$ with $d(n, \chi) > 0$, not only maximizing $(1, \chi)$. Currently, neither the statement nor the proof mentions $n \ge 2$ or non-maximizing $\chi$.
- **Required Revision:** State in Theorem~\ref{thm:concave_nsc}(3)(c) that $\int_0^S \tilde{q}_{n,\chi}(s)\varphi(s)^2 ds > 0$ holds for every nonzero nonnegative concave $\varphi \in H_0^1(0, S)$ and **every** $n \ge 1$ and $\chi$ with $d(n, \chi) > 0$ (and $= 0$ for $n = 0$), and include the 2-line proof via $\tilde{q}_{n,\chi} \ge \frac{\mu_\chi}{\mu_1}\tilde{q}_{1,\chi_{\max}}$ from Lemma~\ref{lem:spectral_threshold}(3).

### Major Issue 3 — False Proof Step for Irreducible $G$ in Lemma~\ref{lem:spectral_threshold}(3) (`04_proofs.tex`, line 194)
- **Quantifier & Hypothesis Self-Check:** Does this break the *formula* $\acrit(R, k) = N(1 + \frac{N-1}{2\gamma_k})$? **No.** It breaks the *proof* on line 194, which asserts $G$ irreducible on $\mathbb{R}^N \implies r = 1, N_1 = N, \gamma_1 = \gamma_k$. For $B_N$ ($k_\ell = 0 < k_s$) one has $r = N, N_\ell = 1$, and for $B_2 = I_2(4)$ ($k_s = 0 < k_\ell$) one has $r = 2, N_\ell = 1$; both satisfy every hypothesis of Lemma~\ref{lem:spectral_threshold}(3) ($G$ acts irreducibly on $\mathbb{R}^N$, $k \not\equiv 0$ is $G$-invariant).
- **Required Revision:** Replace line 194 by: *"If $G$ acts irreducibly on $\mathbb{R}^N$ (with $k \not\equiv 0$), then by Part (1) the real symmetric matrix $M_k$ commutes with the irreducible action of $G$ on $\mathbb{R}^N$, so $M_k = \frac{\operatorname{tr}(M_k)}{N}I_N = \frac{2\gamma_k}{N}I_N$ (even if $\Ract \subsetneq R$ is reducible), giving $\|M_k\|_{\mathrm{op}} = 2\gamma_k/N$ and $\acrit(R, k) = N(1 + \frac{N-1}{2\gamma_k})$."* Likewise clarify the $I_2(m)$ bullet in the proof of Proposition~\ref{prop:coxeter_table} (`05_applications.tex`, line 32) that $G = G(I_2(m))$ acts irreducibly on $\mathbb{R}^2$ (so $M_k = \gamma_k I_2$ even at $m = 4$ when $k_1 = 0$ or $k_2 = 0$ and $\Ract = A_1 \times A_1$).

---

# Minor Issues & Hypothesis Table Audit

### Minor Manuscript Issues
1. **Real vs. Complex Subspace Mismatch (`02_setup.tex` line 82 & `03_main_results.tex` line 137):** $\mathcal{P}_n$ is defined over $\mathbb{C}$ ($\mathcal{P}_1 \cong \mathbb{C}^N$), whereas $E_{\max}(M_k) = \bigoplus W_\ell \subset \mathbb{R}^N$ is defined over $\mathbb{R}$. Writing $E_{\max}(M_k) \subset \mathbb{R}^N \cong \mathcal{P}_1$ and $\mathcal{Y}(\alpha) = \mathcal{P}_0 \oplus E_{\max}(M_k)$ should instead denote its complexification $E_{\max}(M_k)_\mathbb{C} \subset \mathbb{C}^N \cong \mathcal{P}_1$.
2. **Table~\ref{tab:coxeter} Caption Mismatch (`05_applications.tex` line 11):** The caption reads *"Explicit values of $\gamma_k$, $\|M_k\|_{\mathrm{op}}$, and $\acrit(R, k)$"*, but Table~\ref{tab:coxeter} has no $\gamma_k$ column (only Root system, Dimension, $\|M_k\|_{\mathrm{op}}$, $\acrit(R, k)$). Either add the $\gamma_k$ column or remove $\gamma_k$ from the caption.
3. **Neighborhood Requirement for Mollified Cutoff (`04_proofs.tex` line 224):** In `thm:signed_symmetrization` (`(iii) => (i)`), require $\eta \equiv 1$ on an **open neighborhood** of $\supp(\psi)$ inside $(a, b)$ (not merely on $\supp(\psi)$) so that convolving $W_T$ with a sufficiently narrow mollifier keeps $\supp(w_T) \subset \{\eta = 1\}$.
4. **Smoothness at Center of Radial Bump (`04_proofs.tex` line 523) & Empty-Set $\min$ (line 521):** In `prop:markov_threshold`, choosing an arbitrary $\phi \in C_c^\infty([0, \varepsilon))$ produces a conical (only Lipschitz) singularity in $\phi(|x \mp x_0|)$ at $\pm x_0$ unless $\phi$ is constant near $0$ (or even in $C_c^\infty(-\varepsilon, \varepsilon)$); also specify $\min \emptyset := +\infty$ on line 521 for $N = 1$ and $\mathbb{Z}_2^N$ where $\{\beta \in R^+ \setminus \{\alpha\} : \beta \not\perp \alpha\} = \emptyset$.
5. **Garbled Parenthetical on $\delta_0$ (`04_proofs.tex` line 95):** When $\Omega = \mathbb{R}^N \setminus \{0\}$, $\partial\Omega = \{0\}$, so $\delta_0 = \dist(K, \partial\Omega) = \dist(K, \{0\}) \in (0, \infty)$ is already finite and positive (not $\infty$).
6. **Edge Case $N = 1, k = 0$ & Redundant Condition in `cor:power_weights` (`03_main_results.tex` lines 123 & 134):**
   - Part (1) states the zero set of $\CDunkl(\alpha)$ for "$N \ge 2$" and for "$N = 1$ and $k > 0$", omitting $N = 1, k = 0$ (where $\CDunkl(\alpha) = 0 \iff \alpha = 1 = 2 - d_k$).
   - Part (2) writes *"Whenever $d_k > 1$ and $k \not\equiv 0$"*: since $N \ge 1$ and $k \not\equiv 0 \implies \gamma_k > 0 \implies d_k = N + 2\gamma_k > 1$, the hypothesis $d_k > 1$ is strictly redundant.

### Audit of `docs/hypotheses.md` (Tables A & B)
- **Redundant hypothesis in manuscript:** `$d_k > 1$` alongside `$k \not\equiv 0$` in `cor:power_weights`(2).
- **Missing needed hypotheses in Table B (Ablation):**
  1. `lem:weighted_identities`: missing `V` real-valued (essential for $\operatorname{Re}$ step) and `V \in C^1([r_1, r_2]), V > 0` in Part (3).
  2. `thm:concave_nsc`: missing `finite shell` ($0 < r_1 < r_2 < \infty$) for Part (3)(a) — on $\mathbb{R}^N \setminus \{0\}$ with $V(r) = r^\alpha$ ($\alpha > \max(2, \acrit)$), no positive constant $W \equiv \Lambda_1 > 0$ satisfies~\eqref{eq:ineqC}, so boundedness of the shell is strictly needed.
  3. `prop:markov_threshold`: missing `V > 0` and `V \in C^1([r_1, r_2])` (required in Part (2) for closedness and equivalence with $H_{k,0}^1(A_N)$).
  4. `cor:power_weights`: missing `k \not\equiv 0` for the three-phase classification in Part (2) (for $k \equiv 0$, $\acrit = +\infty$).
  5. `prop:coxeter_table`: completely absent from Table B — should add ablation rows for `k \not\equiv 0` and for `$m \ge 4$` in even $I_2(m)$ (since $m = 2$ gives $\mathbb{Z}_2^2$, where $k_1 \neq k_2$ violates $\|M_k\|_{\mathrm{op}} = \frac{m}{2}(k_1 + k_2)$).
- **Table A (Non-Vacuity) Strength Note:** `code/python/verify_symbolic.py` tested only total $I_{\mathrm{bound}} > 10^5$ in `thm:concave_nsc`(3)(c) (missing the broken $I_-$ asymptotic bound) and tested `lem:weighted_identities` only on $A_2$ with $V = e^{0.8r}$ (omitting $N=1$, $B_3$, anisotropic $k$, `eq:mode_diag`, and $\Lipc$). Running the new adversarial script `referee_b_round1_falsification.py` will close these verification blind spots.
