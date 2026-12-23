# Proof Map & Lean Verification Plan — Sharp k-Block Phase Transitions in Wasserstein-1 and Improved Kolmogorov Bounds under the Truncated Rotar Functional

Lean module: `Papers.Y2026RotarKblockPhaseTransition` (`~/lean_workspace/Papers/Y2026RotarKblockPhaseTransition`)  
Default paper tier: **Tier 2**

## Claims ledger (machine-readable)

Checked by `shared/scripts/claims_audit.py` and the Stop hook. Every `\label{thm:|lem:|prop:|cor:|conj:|claim:...}` in the manuscript needs one row.

<!-- claims-ledger:start -->
| Label | Kind | Statement hash | Context hash | Status | Check script | Lean symbol | External sources | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `lem:W_lower_bound` | lemma | 71c347d4fdfb | 44a63b193c81 | proved, py-checked, lean-t2, referee-reviewed | code/python/verify_core_lemmas.py | Papers.Y2026RotarKblockPhaseTransition.rotarPrim_lower_bound | — | Sharp constants 2 and 1/4 |
| `lem:one_sided_lip` | lemma | 6385efa939ba | b1953491b16d | proved, lean-t2, referee-reviewed | — | Papers.Y2026RotarKblockPhaseTransition.one_sided_lip_peak_bound | — | Fixed Theta <= 1 & full ramp H=M/L |
| `lem:proper_subsets` | lemma | 8861c3a5f3f3 | 4500f501d752 | proved, referee-reviewed | — | — | — | Bergstrom proper subsets O(k_blk) |
| `lem:gauss_contraction` | lemma | 956de4f67e07 | 8f9aab5e9098 | proved, py-checked, referee-reviewed | code/python/verify_core_lemmas.py | — | — | Scale-invariant in theta_2 |
| `prop:mattner_baseline` | proposition | 56eba6b6bd72 | 4500f501d752 | proved, cited, referee-reviewed | — | — | mattner2024 Thm~3.2 | Baseline 1/2 for k >= 2 |
| `prop:lattice_nogo` | proposition | 14d252875fdf | 4500f501d752 | proved, referee-reviewed | — | — | — | Exact hZ via IVT + Chebyshev/pigeonhole |
| `thm:W1_kblock_phase` | theorem | 81116d714653 | 4500f501d752 | proved, py-checked, referee-reviewed | code/python/verify_core_lemmas.py | — | vallender1974 Eq.~(1); lieb2001 Ch.~3 | Early saturation at k=3 (const 48; k=2 const 8*sqrt(3)*192^(1/12)) |
| `thm:k2_bilinear_key` | theorem | 84128f93cfc8 | 4500f501d752 | proved, referee-reviewed | — | — | — | Zero-log uniform tiling (l>=2, l<=-3, delta_* <= 1/4) |
| `thm:k4_kolmogorov` | theorem | dcf56289c46e | 4500f501d752 | proved, referee-reviewed | — | — | — | k=4 exponent 5/8 > 1/2 (fixed Gaussian smoothing) |
| `thm:subadditivity` | theorem | 2631ec72c364 | 8f9aab5e9098 | proved, py-checked, referee-reviewed | code/python/verify_core_lemmas.py | — | bikelis1966 Thm~1; vallender1974 Eq.~(1) | 3 regimes (const 16 for R_2) + C_0 >= 1.945197 |
<!-- claims-ledger:end -->

## Detailed proof map (human-readable)

| Result ID | LaTeX Label | Short Statement | Lean Tier Target | Lean File / Symbol | Back-translated? | Status | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `Lemma 3.1` | `lem:W_lower_bound` | $w(x+y) \le 2(w(x)+w(y))$, $\|W(u)-W(v)\| \ge \frac{1}{4}\|u-v\|\max(w(u),w(v))$ | Tier 2 | `CoreLemmas.lean` (`rotarWeight_subadditive`, `rotarPrim_lower_bound`) | **Yes (Blind Pass)** | Proved (0 sorry) | Sharp constant 1/4 |
| `Lemma 4.1` | `lem:one_sided_lip` | One-sided Lipschitz peak & $W_1$ balance ($\Theta \le 1$) | Tier 2 | `CoreLemmas.lean` (`one_sided_lip_peak_bound`, `w1_from_kappa1_balance`) | **Yes (Blind Pass)** | Proved (0 sorry) | Repaired after Round 1 |
| `Theorem 3.2` | `thm:W1_kblock_phase` | Complete $W_1$ $k$-block ladder $\min((k+1)/4,1)$ | Tier 2 (exponents) | `CoreLemmas.lean` (`k2_rearrangement_exponent`) | **Yes (Blind Pass)** | Proved (paper) | Full Tier 3 deferred to Paper B |
| `Theorem 3.5` | `thm:k2_bilinear_key` | Zero-log bilinear $\|F_{R_2}\|_\infty \lesssim (\kappa_1\kappa_2)^{1/4}$ | Tier 2 (tiling balance) | `CoreLemmas.lean` (`tiling_delta_cancel`) | **Yes (Blind Pass)** | Proved (paper) | — |
| `Theorem 3.6` | `thm:k4_kolmogorov` | $k=4$ Kolmogorov bound $\tilde{\kappa}_{m,\mathrm{blk}}^{5/8}$ | Tier 2 (balance) | `CoreLemmas.lean` (`k4_smoothing_balance`) | **Yes (Blind Pass)** | Proved (paper) | — |
| `Theorem 3.8` | `thm:subadditivity` | Subadditivity (3 regimes) + $C_0 \ge 1.945197$ | Tier 2 (weights) | `CoreLemmas.lean` (`rotarWeight_subadditive`, `rotarPrim_lower_bound`) | **Yes (Blind Pass)** | Proved (paper) | — |
