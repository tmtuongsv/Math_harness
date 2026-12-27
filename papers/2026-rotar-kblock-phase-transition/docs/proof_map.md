# Proof Map & Lean Verification Plan — Sharp k-Block Phase Transitions in Wasserstein-1 and Improved Kolmogorov Bounds under the Truncated Rotar Functional

Lean module: `Papers.Y2026RotarKblockPhaseTransition` (`~/lean_workspace/Papers/Y2026RotarKblockPhaseTransition`)  
Default paper tier: **Tier 2 (auxiliary real-variable / algebraic lemmas only; main probability theorems are NOT formalized in Lean — full Tier 3 formalization is deferred to a separate companion project)**

## Claims ledger (machine-readable)

Checked by `shared/scripts/claims_audit.py` and the Stop hook. Every `\label{thm:|lem:|prop:|cor:|conj:|claim:...}` in the manuscript needs one row.

<!-- claims-ledger:start -->
| Label | Kind | Statement hash | Context hash | Status | Check script | Lean symbol | External sources | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `lem:W_lower_bound` | lemma | `fbda0bdf9253` | `079c293ed287` | proved, py-checked, lean-t2, referee-reviewed | code/python/verify_core_lemmas.py | Papers.Y2026RotarKblockPhaseTransition.rotarPrim_lower_bound | — | Auxiliary inequalities (2 and 1/4) and W'=w derivative formalized; sharpness checked in Python |
| `lem:one_sided_lip` | lemma | `d9d736fb7dd4` | `28d2d5db1a66` | proved, lean-t2, referee-reviewed | — | Papers.Y2026RotarKblockPhaseTransition.one_sided_lip_peak_bound | — | Algebraic peak & W1 balance steps formalized in Lean; analytic ramp step proved in TeX |
| `lem:proper_subsets` | lemma | `2fd1cd41e782` | `7a1eb9ea1529` | proved, referee-reviewed | — | — | — | Bergstrom proper subsets O(k_[j]) for arbitrary j blocks with Theta_b in [c_0,1]; explicit L1 constant |
| `lem:lattice_w1_lb` | lemma | `a5bca4da2d67` | `079c293ed287` | proved, referee-reviewed | — | — | — | Elementary lattice lower bound W_1(P,Q) >= q_Theta(1) h / 4 on [-1,1] |
| `lem:gauss_contraction` | lemma | `0ef4962fe0a8` | `9edb32e4280d` | proved, py-checked, referee-reviewed | code/python/verify_core_lemmas.py | — | — | Scale-invariant C_gc < 6.60; TeX proof + Python check |
| `prop:mattner_baseline` | proposition | `82c7cbd582b0` | `ef68b297e162` | proved, cited, referee-reviewed | — | — | mattner2024 Thm~3.2 | Baseline 1/2 for k >= 2 (also direct from thm:k2_bilinear_key) |
| `prop:kolmogorov_lower` | proposition | `cdd08ed1cf00` | `ef68b297e162` | proved, cited, referee-reviewed | — | — | tran2026sharp | Recalled/adapted general k-block Kolmogorov ceiling min(k/4, 1) via Y_r^{otimes k} and Rademacher |
| `prop:lattice_nogo` | proposition | `4025bac4cd69` | `ef68b297e162` | proved, py-checked, referee-reviewed | code/python/verify_core_lemmas.py | — | — | Exact hZ via IVT (Sheppard -h^2/12), lem:lattice_w1_lb, and Chebyshev/pigeonhole |
| `thm:W1_kblock_phase` | theorem | `f2d22e0c6fd1` | `4dc0d9d7422e` | proved, py-checked, referee-reviewed | code/python/verify_core_lemmas.py | — | vallender1974 Eq.~(1); bikelis1966 Thm~1 | Early saturation at k=3 (const 48; k=2 const 8*sqrt(3)*192^(1/12)); arbitrary sub-blocks Theta_b in [c_0,1] |
| `thm:k2_bilinear_key` | theorem | `4fc4fbca5c32` | `7a1eb9ea1529` | proved, referee-reviewed | — | — | — | Zero-log uniform tiling (T_l, J_l, delta_* <= 1/4) for any Theta_1, Theta_2 in [c_0,1] |
| `thm:k4_kolmogorov` | theorem | `da6126270882` | `ef68b297e162` | proved, py-checked, referee-reviewed | code/python/verify_core_lemmas.py | — | — | Recursive Kolmogorov bounds for all k >= 4: e_k = (1 + e_{k-3})/2 -> 1 exponentially (e_4=5/8, e_5=3/4, ...) |
| `thm:subadditivity` | theorem | `e51399c5076e` | `9edb32e4280d` | proved, py-checked, referee-reviewed | code/python/verify_core_lemmas.py | — | bikelis1966 Thm~1; vallender1974 Eq.~(1) | C_sub,2 < 22.60; explicit C''=9 shift/scale; 3-regime lift; C_gauss > 1.9451967 |
<!-- claims-ledger:end -->

## Detailed proof map (human-readable)

> **Important scope note on Lean 4 verification:** `Statements.lean` is intentionally empty. The ten zero-`sorry` declarations in `CoreLemmas.lean` verify only the deterministic weight inequalities (`rotarWeight_subadditive`, `rotarPrim_lower_bound`), the derivative identity `W' = w` (`rotarPrim_hasDerivAt`), and seven scalar algebraic/balancing steps (`one_sided_lip_peak_bound`, `w1_from_kappa1_balance`, `k2_rearrangement_exponent`, `k2_rearrangement_exponent_symm`, `kolmogorov_recursion_balance`, `k4_smoothing_balance`, `tiling_delta_cancel`). None of the measure-theoretic / probabilistic proofs of Theorems~\ref{thm:W1_kblock_phase}--\ref{thm:subadditivity} are formally verified in Lean in this paper.

| Result ID | LaTeX Label | Short Statement | Lean Scope | Lean File / Symbol | Status | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `Lemma 3.1` | `lem:W_lower_bound` | $w(x+y) \le 2(w(x)+w(y))$, $|W(u)-W(v)| \ge \frac{1}{4}|u-v|\max(w(u),w(v))$ | Tier 2 (inequalities; sharpness in Python/TeX) | `CoreLemmas.lean` (`rotarWeight_subadditive`, `rotarPrim_lower_bound`) | Proved (0 sorry) | Sharp constants 2 and 1/4 |
| `Lemma 4.1` | `lem:one_sided_lip` | One-sided Lipschitz peak & $W_1$ balance ($\Theta \le 1$) | Tier 2 (algebraic steps only) | `CoreLemmas.lean` (`one_sided_lip_peak_bound`, `w1_from_kappa1_balance`) | Proved (0 sorry for algebraic steps) | `w1_from_kappa1_balance` synced to `ε ∈ (0,1]` + `max` branch |
| `Theorem 3.2` | `thm:W1_kblock_phase` | Sharp-exponent $W_1$ $k$-block ladder $\min((k+1)/4,1)$ | Algebraic step only (`k2_rearrangement_exponent`); Tier 3 deferred | `CoreLemmas.lean` (`k2_rearrangement_exponent`) | Proved (TeX) | Full Tier 3 deferred to Paper B |
| `Proposition 3.5` | `prop:kolmogorov_lower` | Kolmogorov $k$-block lower-bound ceiling $\min(k/4, 1)$ | None (TeX only) | — | Proved (TeX) | Added after external Round 2 review |
| `Theorem 3.6` | `thm:k2_bilinear_key` | Zero-log bilinear $\|F_{R_2}\|_\infty \lesssim (\kappa_1\kappa_2)^{1/4}$ | Algebraic step only (`tiling_delta_cancel`); Tier 3 deferred | `CoreLemmas.lean` (`tiling_delta_cancel`) | Proved (TeX) | Explicit positive/negative tile proof |
| `Theorem 3.7` | `thm:k4_kolmogorov` | Recursive Kolmogorov bounds $e_k = (1+e_{k-3})/2 \to 1$ ($k \ge 4$) | Algebraic balance step only (`kolmogorov_recursion_balance`, `k4_smoothing_balance`); Tier 3 deferred | `CoreLemmas.lean` (`kolmogorov_recursion_balance`, `k4_smoothing_balance`) | Proved (TeX) | Inductive Stieltjes IBP + table-free smoothing ($9/8, 9/2$) |
| `Theorem 3.9` | `thm:subadditivity` | Subadditivity ($C_{\mathrm{sub},2}<22.60$, 3-regime lift) + $C_{\mathrm{gauss}} > 1.9451967$ | Weight inequalities only; Tier 3 deferred | `CoreLemmas.lean` (`rotarWeight_subadditive`, `rotarPrim_lower_bound`) | Proved (TeX) | Detailed 4-step Bikelis & scaling proofs |
