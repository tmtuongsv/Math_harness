<!-- manuscript-hash: 6ca122c1d2a52755 -->
<!-- referee-stamped-at: 2026-12-13T14:07:58+00:00 -->
<!-- referee-models: A=pro,B=inherit,C=flash,Editor=pro,Blind=inherit -->
# Adversarial Referee Report — `2026-sharp-rotar-exponents`

## Executive Summary
All five reviewers (Referees A, B, C, Editor, Blind Proof Reconstruction) evaluate the current draft as an **early skeleton** (`Reject in current form / Major Revision required` for *EJP* / *Bernoulli*), identifying several concrete mathematical and structural gaps that must be fixed before further development:

## Major Findings
1. **Missing definitions of $\kappa_1, \kappa_m, \kappa_{m,b}$ and truncated vs. untruncated contradiction (`02_setup.tex`, `04_proofs.tex`):**
   - $\kappa_m$ and $\kappa_{m,b}$ are never defined in `02_setup.tex`.
   - `04_proofs.tex:30` defines $\kappa_1(X) = \int_{\mathbb{R}} x^2 |F_X(x) - \Phi(x)|\,dx$ (untruncated, which is $+\infty$ whenever $\mathbb{E}|X|^3 = \infty$), contradicting `(A1)` ("no third-moment finiteness is assumed").
2. **Arithmetic & edge-case flaws in `thm:w1_upper` (`04_proofs.tex`):**
   - **Arithmetic error:** $(2+\sqrt{2})(4.12)^{2/3} + 1 \approx 9.7745 > 9.77$ (fails for $\kappa_1 \in (0.991, 1]$). *(Note: Blind Reconstruction showed $W_1 \le \sqrt{8}\kappa_1^{1/2} \approx 2.83\,\kappa_1^{1/2}$ holds unconditionally for truncated $\kappa_1$ using $\Delta \le 1$.)*
   - **Division by zero & $\delta=1$ case:** $\delta = \min(1, (\kappa_1/\Delta)^{1/3})$ divides by zero at $\Delta = 0$, and the intermediate bound $\sqrt{2\kappa_1\Delta} \le \sqrt{2}\Delta^{2/3}\kappa_1^{1/3}$ is false when $\kappa_1 > \Delta$.
   - **Uncited inequality:** $\Delta \le 4.12\,\kappa_1^{1/4}$ is used without proof or citation.
3. **Missing lower bound $\kappa_1(Y_r) = \Omega(r^4)$ & overclaimed minimax optimality (`thm:sharp_lower`):**
   - `04_proofs.tex:17` proves only $\kappa_1(Y_r) = \mathcal{O}(r^4)$, not $\Omega(r^4)$.
   - $Y_r$ is $m=1$, and matching universal upper bounds for $m \ge 2$ are not yet proved.
4. **Overclaiming on Random Sums & `thm:k_block_phase` (`01_intro.tex`, `02_setup.tex`, `04_proofs.tex`):**
   - Title and `(A3)` promise random-sum results ($S_{\nu_n}, E_n$), which are absent from `03_main_results.tex`.
   - `thm:k_block_phase` is only a sketch; Step 2's smooth-tail claim ($\mathcal{O}(\kappa_{m,b})$) is false as stated for localized perturbations away from $0$.
5. **Lean 4 & Ledger Sync (`docs/proof_map.md`, `CoreLemmas.lean`):**
   - `Definitions.lean` and `Statements.lean` are empty; `docs/lit_matrix.md` and `docs/notation.md` are unpopulated.

## Minor & Typos
- Replace Markdown backticks `` `(A1)` `` with `(A1)` in `.tex` files; fix `Abstract should precede \maketitle` in `amsart`; fix 6 overfull `\hbox`es.

## Editor Assessment
- **Verdict:** **Reject in current form / Major Revision required** for *EJP* / *Bernoulli*. Genuine Q1 novelty requires completing `thm:k_block_phase` and unconditional $m \ge 2$ $W_1$ bounds.
