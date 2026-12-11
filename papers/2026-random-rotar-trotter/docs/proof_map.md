# Proof Map & Lean Verification Plan — Trotter-Operator Proof and Convergence Rates for the Random Rotar Central Limit Theorem

Lean module: `Papers.Y2026RandomRotarTrotter` (`~/lean_workspace/Papers/Y2026RandomRotarTrotter`)  
Current paper tier: **Tier 3** (`Total sorry = 0` across all 10 files, `6483 jobs`, `#print axioms` clean on all 8 public theorems in `Statements.lean` via `AxiomAudit.lean` and all 12 core lemmas in `CoreLemmas.lean`)

## Claims ledger (machine-readable)

Checked by `shared/scripts/claims_audit.py` and the Stop hook. Status tokens: `stated`, `conjecture`, `sketch`, `proved`, `cited`, `py-checked`, `lean-t1`, `lean-t2`, `lean-t3`, `referee-reviewed`. Only `proved` / `lean-t3` / `cited` claims may be announced in the abstract or introduction. Script paths are relative to the paper directory.

<!-- claims-ledger:start -->
| Label | Kind | Status | Check script | Lean symbol | External sources | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `lem:rotar_global_bound` | lemma | proved, py-checked, lean-t3 | `code/python/verify_symbolic.py` | `rotar_global_bound`, `rotar_chars_unit_bounds` | — | py: numeric check on Exp(1)-1 and scaled t(3) |
| `lem:equiv_char` | lemma | proved, lean-t3 | — | `rotar_char_equiv` | — | |
| `lem:ibp_trotter` | lemma | proved, lean-t3 | — | `trotter_ibp_bound` | — | |
| `thm:trotter_rate` | theorem | proved, lean-t3 | — | `random_rotar_trotter_rate` | — | |
| `lem:smoothing` | lemma | proved, py-checked, lean-t3 | `code/python/verify_symbolic.py` | `trotter_kolmogorov_smoothing` | — | py: psi_7 cutoff sup-norms |
| `thm:kolmogorov_wasserstein_rates` | theorem | proved, lean-t3 | — | `random_rotar_kolmogorov_rate`, `random_rotar_wasserstein_kappa_rate` | — | constants 4.12 / 2.00 / 2.79 / 2.03 |
| `prop:lower_bounds` | proposition | proved | — | — | — | Old table says "SymPy & SciPy verified" but no dedicated script exists in `code/`; add one before marking py-checked |
| `thm:anscombe_rotar` | theorem | proved | — | — | — | Analytic proof only (Rényi mixing + Kolmogorov maximal inequality); not formalized |
<!-- claims-ledger:end -->

## Detailed proof map (human-readable)

| Result ID | LaTeX Label | Short Statement | Lean Tier Target (1/2/3) | Lean File / Symbol | Status | Notes / Mathlib Gaps |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `Lemma 1` | `lem:rotar_global_bound` | $\int_{\mathbb{R}} \|u\|\,\|F_X(u) - \Phi_\sigma(u)\|\,du \le \sigma^2$, hence $\mathcal{R}_m(\varepsilon) \le 1$ and $\kappa_m \le 1$ | Tier 3 | `Statements.lean` (`rotar_global_bound`, `rotar_chars_unit_bounds`), `CoreLemmas.lean`, `LindebergRotar.lean` | Tier 3 proved (`0` `sorry`) | Layer-cake proof via `lintegral_rpow_eq_lintegral_meas_lt_mul`; `[propext, Classical.choice, Quot.sound]` |
| `Lemma 2` | `lem:equiv_char` | $\varepsilon \mathcal{R}_{\nu_n}^{\mathrm{rand}}(\varepsilon) \le \kappa_{\nu_n}^{\mathrm{rand}} \le \varepsilon + \mathcal{R}_{\nu_n}^{\mathrm{rand}}(\varepsilon)$, $\kappa^{\mathrm{rand}} \to 0 \iff \forall \varepsilon > 0, \mathcal{R}^{\mathrm{rand}}(\varepsilon) \to 0$, and Random Lindeberg $\implies$ Random Rotar | Tier 3 | `Statements.lean` (`rotar_char_equiv`), `CoreLemmas.lean`, `LindebergRotar.lean` (`random_lindeberg_implies_rotar`) | Tier 3 proved (`0` `sorry`) | Full equivalence plus Random Lindeberg $\implies$ Random Rotar proved cleanly; `[propext, Classical.choice, Quot.sound]` |
| `Lemma 3` | `lem:ibp_trotter` | Integration-by-parts representation and single-summand Trotter bounds on $C_B^2(\mathbb{R})$ and $C_B^3(\mathbb{R})$ | Tier 3 | `Statements.lean` (`trotter_ibp_bound`), `CoreLemmas.lean`, `IBPTrotter.lean` (`trotter_ibp_bound_proof`) | Tier 3 proved (`0` `sorry`) | Full 1D IBP proved via FTC + Fubini without Lebesgue-Stieltjes machinery; all 4 parts verified; `[propext, Classical.choice, Quot.sound]` |
| `Theorem 1` | `thm:trotter_rate` | Pure Trotter-operator proof of Random Rotar CLT and $d_T$ convergence rates without characteristic functions | Tier 3 | `Statements.lean` (`random_rotar_trotter_rate`), `TrotterTelescoping.lean`, `MainTheorems.lean` (`random_rotar_clt_proof`) | Tier 3 proved (`0` `sorry`) | Operator composition telescoping (`trotterFold`), $\mathbb{E}[W_n^2]=1$ tightness, Gaussian convolution density, and Portmanteau/weak convergence proved; `[propext, Classical.choice, Quot.sound]` |
| `Lemma 4` | `lem:smoothing` | Trotter-to-Kolmogorov ($\psi_7$ cutoff) and Trotter-to-$W_1$ (Gaussian convolution) smoothing inequalities | Tier 3 | `Statements.lean` (`trotter_kolmogorov_smoothing`), `CoreLemmas.lean`, `GaussianSmoothingW1.lean` (`wasserstein1_smoothing_bound`) | Tier 3 proved (`0` `sorry`) | $\psi_7 \in C_B^3$ norms + Gaussian kernel differentiation under the integral sign (avoiding Rademacher); `[propext, Classical.choice, Quot.sound]` |
| `Theorem 2` | `thm:kolmogorov_wasserstein_rates` | Explicit Kolmogorov ($\Delta_{\nu_n} \le 4.12 (\kappa_{\nu_n}^{\mathrm{rand}})^{1/4}$, $\Delta_{\nu_n} \le 2.00 \Lambda_{\nu_n}^{1/4}$) and Wasserstein ($W_1 \le 2.79 (\kappa_{\nu_n}^{\mathrm{rand}})^{1/3}$, $W_1 \le 2.03 \Lambda_{\nu_n}^{1/3}$) rates | Tier 3 | `Statements.lean` (`random_rotar_kolmogorov_rate`, `random_rotar_wasserstein_kappa_rate`), `CoreLemmas.lean`, `MainTheorems.lean` | Tier 3 proved (`0` `sorry`) | All 5 rates (including unconditional $W_1$ in $\kappa_{\nu_n}^{\mathrm{rand}}$ via $g_M$ + DCT) proved; `[propext, Classical.choice, Quot.sound]` |
| `Proposition` | `prop:lower_bounds` | Sharpness of $O(\Lambda_m)$ on $C_B^3(\RR)$ and lower bound $\Delta(X_r, Z) = \Theta(\kappa_1(X_r)^{1/3})$, $W_1(X_r, Z) = \Theta(\kappa_1(X_r)^{2/3})$ in the Rotar class | N/A | SymPy & SciPy verified | Verified | Shows $\Delta \le C\kappa^\alpha$ is impossible for $\alpha > 1/3$ |
| `Theorem 3` | `thm:anscombe_rotar` | Anscombe--Rotar CLT for dependent random indices / stopping times under $B_{\nu_n}^2 / B_{k_n}^2 \xrightarrow{p} \tau > 0$ | N/A | Manuscript `03_main_results.tex` & `04_proofs.tex` | Proved | Pure Trotter + Rényi mixing + Kolmogorov maximal inequality; no Feller or independence needed |
| `Examples 1--3` | `ex:nonfeller`, `ex:sparse_random`, `ex:stopping_time` | Non-Feller mixture, genuinely random-index sparse bad sequence ($\limsup \kappa_m > 0$ yet $\kappa_{\nu_n}^{\mathrm{rand}} \to 0$), and dependent stopping time | N/A | `plot_nonfeller_rotar.R` & Python verified | Verified | Separates Random Rotar from both Feller/Lindeberg and deterministic Rotar |
