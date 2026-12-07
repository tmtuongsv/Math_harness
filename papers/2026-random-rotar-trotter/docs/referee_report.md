# Adversarial Referee Report (Round 2 — Post-Tier-3 & Expanded Manuscript Audit)

- **Paper:** *Trotter-Operator Proof and Convergence Rates for the Random Rotar Central Limit Theorem* (`2026-random-rotar-trotter`)
- **Audit Date:** 2026-12-07
- **Initial Round-2 Verdict:** `Major Revision` (0 issues in the 8 Lean-4-formalized theorems; 3 repairable proof-rigor gaps in the new non-Lean analytical proofs, 6 minor items, 2 typos)
- **Post-Revision Verdict:** **`Accept`** (all 3 `Major`, 6 `Minor`, and 2 `Typo` items resolved and re-verified)

---

## 1. Major Issues (All Resolved)

1. **`[Major-A1]` Decoupling $\sum_r \EE[(|S_{m_n^-(r)}|/B_{m_n^-(r)})\ind_{A_r}]$ without a $(2R+1)$ factor in Theorem 3.9 (`thm:anscombe_rotar`, `04_proofs.tex`):**
   - *Diagnosis:* Because $A_r \in \mathcal{H}$ is not independent of $Y_{n,r} := |S_{m_n^-(r)}|/B_{m_n^-(r)}$, using $\EE[Y_{n,r}] \le 1$ term-by-term would incur $(2R+1)\frac{\delta}{2}$ where $R \asymp 1/\delta$.
   - *Resolution:* Strengthened the $\sigma(\mathcal{F}_k, \mathcal{G})$ approximation condition to $\sum_{r \in \mathcal{R}_+} \PP(A_r \triangle A_{r,k})^{1/2} < \eta$, decomposed $|S_{m_n^-(r)}| \le |S_k| + |S_{m_n^-(r)} - S_k|$, and applied Cauchy–Schwarz on $A_r \setminus A_{r,k}$ plus independence of $S_{m_n^-(r)} - S_k$ from $A_{r,k}$ to prove $\sum_{r \in \mathcal{R}_+} \EE[Y_{n,r}\ind_{A_r}] \le 1 + 2\eta + o(1)$, yielding $(1+2\eta)\frac{\delta}{2} \to 0$ cleanly as $\delta \to 0^+$.
2. **`[Major-A2]` Well-definedness of $m_n^\pm(r)$ and $M_{n,r}$ when $J_{n,r} = \emptyset$ (`04_proofs.tex`):**
   - *Diagnosis:* For non-Feller geometric variance sums ($B_m^2 = 2^{m-1}$), many grid intervals $[a_r B_{k_n}^2, a_{r+1} B_{k_n}^2]$ have $J_{n,r} = \emptyset$ for all $n$.
   - *Resolution:* Restricted all sums over $r$ to the active set $\mathcal{R}_+ := \{r \in \{-R, \dots, R\} : \PP(A_r) > 0\}$, for which $\PP(E_{n,r}) \to \PP(A_r) > 0$ guarantees $E_{n,r} \ne \emptyset$ and $J_{n,r} \ne \emptyset$ for all $n \ge N_0$ and all $r \in \mathcal{R}_+$.
3. **`[Major-A3]` Missing absolute-value bars on $[0, c_r r]$ in $W_1(X_r, Z)$ (`prop:lower_bounds`(b), `04_proofs.tex`):**
   - *Diagnosis:* Since $c_r > 1$, $\Phi(r) - \Phi(u) < 0$ on $(r, c_r r)$ (an $O(r^8)$ error, so asymptotics were unaffected, but the exact equality was strictly false).
   - *Resolution:* Restored $|\Phi(r) - \Phi(u)|$ inside $2\int_0^{c_r r} |\Phi(r) - \Phi(u)|\,du$ and explicitly invoked the 1D Kantorovich–Rubinstein identity $W_1(X_r, Z) = \int_{\RR} |F_r(u) - \Phi(u)|\,du$.

---

## 2. Minor Issues & Typos (All Resolved)

- **`[Minor-A1]` Pure Trotter 4th-order expansion in Proposition 3.8(a):** Replaced the informal reference to Edgeworth expansions (which require Cramér's condition for CDFs) with an explicit fourth-order Trotter telescoping expansion on $f \in C_B^\infty(\RR)$ plus Theorem 3.4(c) applied to $f''' \in C_B^3(\RR)$, and noted $\rho^*(X_1) > 0$ since $\EE[X_1^3] \ne 0$.
- **`[Minor-A2]` Pointwise DCT domination for $\kappa_1(X_r)$:** Stated pointwise convergence for fixed $u > 0$ and explicit MVT domination $0 \le \Phi(u) - \Phi(u/c_r) \le (c_r - 1)u\phi(u/2)$ using $1 < c_r \le c_{1/2} < 2$ for $r \in (0, 1/2)$.
- **`[Minor-A3]` Explicit $n \ge 2$ in Remark 3.10 counterexample:** Added $n \ge 2$ and noted that $B_{\nu_n}^2/B_n^2 = 1 + \ind_{\{X_n \le 0\}}$ are i.i.d.\ $\mathrm{Uniform}\{1, 2\}$.
- **`[Minor-A4]` Non-vanishing in probability in Appendix verification of Example 3.13:** Proved $\frac{S_{n+1}}{B_{n+1}} - \frac{S_n}{B_n} \xrightarrow{d} \mathcal{N}(0, 2 - \sqrt{2}) \not\xrightarrow{p} 0$ instead of relying on positive variance alone.
- **`[Minor-A5]` Explicit definition of deterministic $\Lambda_m$:** Defined $\Lambda_m := B_m^{-3}\sum_{j=1}^m \rho_j^*$ in Theorem 3.4(c) and `docs/notation.md`.
- **`[Minor-A6]` Specify $(k_n)_{n \ge 1}$ in $\NN$:** Added in Theorem 3.9 (`03_main_results.tex`).
- **`[Typo-A1]` & `[Typo-C1]`:** Removed hard `\\` inside `itemize` and corrected `\texttt{lakefile.lean}` to `\texttt{lakefile.toml}` in `04_proofs.tex`.

---

## 3. Verification Summary

- **`check_citations.py`:** `TeX files: 7 | Bib entries: 20 | Cited keys: 20 — PASSED`.
- **`build_latex.py`:** `Errors: 0 | Undef citations: 0 | Undef refs: 0 | Overfull hbox: 0 — PASSED`.
- **`lean_audit.py`:** `Papers.Y2026RandomRotarTrotter` (10 files): `Total sorry: 0`, `AxiomAudit.lean`: 8/8 public theorems depend exclusively on `[propext, Classical.choice, Quot.sound]`.
- **Numerical & Counterexample Checks (Python/SciPy/SymPy & R):**
  - Proposition 3.8(a) against exact $\mathrm{Gamma}(m, 1)$ shifted law: $\sqrt{m}\,\EE[f(S_m/\sqrt{m})] = -0.08776$ at $m=200$ (theoretical $-\sqrt{2}/16 = -0.08839$).
  - Proposition 3.8(b) across $r \in [0.002, 0.49]$: jump at $0$ strictly dominates tail supremum; $\Delta/\kappa_1^{1/3} \to 0.796416$, $W_1/\kappa_1^{2/3} \to 1.589898$.
  - Figure 1 exact quadrature vs. $2^m$-component Gaussian mixture ($m = 2, 5, 8$): max abs error $1.02 \times 10^{-16}$.
