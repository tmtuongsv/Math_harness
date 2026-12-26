# Proof Map & Lean Verification Plan — Sharp k-Block Phase Transitions in Wasserstein-1 and Improved Kolmogorov Bounds under the Truncated Rotar Functional

Lean module: `Papers.Y2026RotarKblockPhaseTransition` (`~/lean_workspace/Papers/Y2026RotarKblockPhaseTransition`)  
Default paper tier: **Tier 2 (auxiliary real-variable / algebraic lemmas only; main probability theorems are NOT formalized in Lean — full Tier 3 formalization is deferred to a separate companion project)**

## Claims ledger (machine-readable)

Checked by `shared/scripts/claims_audit.py` and the Stop hook. Every `\label{thm:|lem:|prop:|cor:|conj:|claim:...}` in the manuscript needs one row.

<!-- claims-ledger:start -->
| Label | Kind | Statement hash | Context hash | Status | Check script | Lean symbol | External sources | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `lem:W_lower_bound` | lemma | `fbda0bdf9253` | `6862281268f4` | proved, py-checked, lean-t2, referee-reviewed | code/python/verify_core_lemmas.py | Papers.Y2026RotarKblockPhaseTransition.rotarPrim_lower_bound | — | Auxiliary inequalities (2 and 1/4) formalized; sharpness checked in Python |
| `lem:one_sided_lip` | lemma | `d9d736fb7dd4` | `e7305a6bf86e` | proved, lean-t2, referee-reviewed | — | Papers.Y2026RotarKblockPhaseTransition.one_sided_lip_peak_bound | — | Algebraic peak & W1 balance steps formalized in Lean; analytic ramp step proved in TeX |
| `lem:proper_subsets` | lemma | `b78fc821bc31` | `df04ef9617ba` | proved, referee-reviewed | — | — | — | Bergstrom proper subsets O(k_blk); TeX proof only |
| `lem:gauss_contraction` | lemma | `b73f0f8ec055` | `c45a604e7019` | proved, py-checked, referee-reviewed | code/python/verify_core_lemmas.py | — | — | Scale-invariant C_gc < 6.60; TeX proof + Python check |
| `prop:mattner_baseline` | proposition | `82c7cbd582b0` | `df04ef9617ba` | proved, cited, referee-reviewed | — | — | mattner2024 Thm~3.2 | Baseline 1/2 for k >= 2 (also direct from thm:k2_bilinear_key) |
| `prop:kolmogorov_lower` | proposition | `8f93ff020e30` | `df04ef9617ba` | proved, referee-reviewed | — | — | — | General k-block Kolmogorov ceiling min(k/4, 1) via Y_r^{otimes k} and Rademacher |
| `prop:lattice_nogo` | proposition | `4025bac4cd69` | `df04ef9617ba` | proved, py-checked, referee-reviewed | code/python/verify_core_lemmas.py | — | — | Exact hZ via IVT (Sheppard -h^2/12) + Chebyshev/pigeonhole |
| `thm:W1_kblock_phase` | theorem | `c75ad8701fe7` | `df04ef9617ba` | proved, py-checked, referee-reviewed | code/python/verify_core_lemmas.py | — | vallender1974 Eq.~(1) | Early saturation at k=3 (const 48; k=2 const 8*sqrt(3)*192^(1/12)); TeX proof (self-contained reverse HL) |
| `thm:k2_bilinear_key` | theorem | 84128f93cfc8 | `df04ef9617ba` | proved, referee-reviewed | — | — | — | Zero-log uniform tiling (l>=2, l<=-3, delta_* <= 1/4); TeX proof only |
| `thm:k4_kolmogorov` | theorem | `5e82907bac1e` | `df04ef9617ba` | proved, referee-reviewed | — | — | — | k=4 exponent 5/8 > 1/2 (Gaussian smoothing + Stieltjes IBP); TeX proof only |
| `thm:subadditivity` | theorem | `d13d5241c9a1` | `c45a604e7019` | proved, py-checked, referee-reviewed | code/python/verify_core_lemmas.py | — | bikelis1966 Thm~1; vallender1974 Eq.~(1) | C_sub,2 < 22.60; 3-regime lift; C_gauss > 1.9451967 |
<!-- claims-ledger:end -->

## Detailed proof map (human-readable)

> **Important scope note on Lean 4 verification:** `Statements.lean` is intentionally empty. The seven zero-`sorry` declarations in `CoreLemmas.lean` verify only the deterministic weight inequalities (`rotarWeight_subadditive`, `rotarPrim_lower_bound`) and five scalar algebraic/balancing steps (`one_sided_lip_peak_bound`, `w1_from_kappa1_balance`, `k2_rearrangement_exponent`, `k4_smoothing_balance`, `tiling_delta_cancel`). None of the measure-theoretic / probabilistic proofs of Theorems~\ref{thm:W1_kblock_phase}--\ref{thm:subadditivity} are formally verified in Lean in this paper.

| Result ID | LaTeX Label | Short Statement | Lean Scope | Lean File / Symbol | Status | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `Lemma 3.1` | `lem:W_lower_bound` | $w(x+y) \le 2(w(x)+w(y))$, $|W(u)-W(v)| \ge \frac{1}{4}|u-v|\max(w(u),w(v))$ | Tier 2 (inequalities; sharpness in Python/TeX) | `CoreLemmas.lean` (`rotarWeight_subadditive`, `rotarPrim_lower_bound`) | Proved (0 sorry) | Sharp constants 2 and 1/4 |
| `Lemma 4.1` | `lem:one_sided_lip` | One-sided Lipschitz peak & $W_1$ balance ($\Theta \le 1$) | Tier 2 (algebraic steps only) | `CoreLemmas.lean` (`one_sided_lip_peak_bound`, `w1_from_kappa1_balance`) | Proved (0 sorry for algebraic steps) | `w1_from_kappa1_balance` synced to `ε ∈ (0,1]` + `max` branch |
| `Theorem 3.2` | `thm:W1_kblock_phase` | Sharp-exponent $W_1$ $k$-block ladder $\min((k+1)/4,1)$ | Algebraic step only (`k2_rearrangement_exponent`); Tier 3 deferred | `CoreLemmas.lean` (`k2_rearrangement_exponent`) | Proved (TeX) | Full Tier 3 deferred to Paper B |
| `Proposition 3.5` | `prop:kolmogorov_lower` | Kolmogorov $k$-block lower-bound ceiling $\min(k/4, 1)$ | None (TeX only) | — | Proved (TeX) | Added after external Round 2 review |
| `Theorem 3.6` | `thm:k2_bilinear_key` | Zero-log bilinear $\|F_{R_2}\|_\infty \lesssim (\kappa_1\kappa_2)^{1/4}$ | Algebraic step only (`tiling_delta_cancel`); Tier 3 deferred | `CoreLemmas.lean` (`tiling_delta_cancel`) | Proved (TeX) | Explicit positive/negative tile proof |
| `Theorem 3.7` | `thm:k4_kolmogorov` | $k=4$ Kolmogorov bound $\tilde{\kappa}_{m,\mathrm{blk}}^{5/8}$ | Algebraic step only (`k4_smoothing_balance`); Tier 3 deferred | `CoreLemmas.lean` (`k4_smoothing_balance`) | Proved (TeX) | Stieltjes IBP boundary justified |
| `Theorem 3.9` | `thm:subadditivity` | Subadditivity ($C_{\mathrm{sub},2}<22.60$, 3-regime lift) + $C_{\mathrm{gauss}} > 1.9451967$ | Weight inequalities only; Tier 3 deferred | `CoreLemmas.lean` (`rotarWeight_subadditive`, `rotarPrim_lower_bound`) | Proved (TeX) | Detailed 4-step Bikelis & scaling proofs |
