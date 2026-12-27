<!-- referee-round: 2 -->
<!-- referee-pack-hash: f3315697155f7dbd -->
<!-- referee-model: Grok-4.5 -->

# External Referee Report — Round 2 (`Grok-4.5`)

_(Transcribed verbatim from `Phản Biện Và Lưu File Markdown.pdf`.)_

# Overall Verdict

**Minor Revision.** The manuscript is a substantial, carefully engineered advance on the companion paper, delivering the first sharp-exponent $W_1$ ladder with early linear saturation at $k = 3$, an unconditional zero-log bilinear Kolmogorov bound at $k = 2$, a genuine crossing of the $1/2$ ceiling at $k = 4$ (exponent $5/8$), and a non-trivial subadditivity theory with an explicit analytic lower bound $C_0 > 1.945$. The real-space finite-difference + reverse Hardy--Littlewood route is correctly executed and demonstrably superior to the Fourier/$L^2$-Plancherel barrier recorded in Remark 3.3. A small number of constant-tracking and measurability justifications need tightening, and the open arbitrary-$m$ lift should be more prominently flagged as a limitation; none of these issues threatens the main theorems.

# Editor Assessment

Novelty relative to the literature matrix and the companion `tran2026sharp` is genuine: the $W_1$ phase transition $\min((k+1)/4, 1)$ with matching lower bounds, the early saturation at $k = 3$ with explicit prefactor $48$, the unconditional geometric-mean bilinear bound, and the $5/8$ Kolmogorov bound at $k = 4$ are not corollaries of Mattner's convolution inequality, classical ideal-metric theory, or the Fourier smoothing used in the companion paper. The lattice no-go (Prop. 3.8) cleanly explains why pure $W_1$-chaining cannot beat exponent $1/2$. Venue fit is excellent for *Theory Probab. Math. Statist.*, *Ann. Probab.*, or *Probab. Theory Related Fields*. Overclaiming is minimal; the abstract and introduction correctly distinguish sharp exponents from sharp constants and block-level from summand-level functionals. The only mild overclaim is the implicit suggestion that the three-regime lift is close to a full solution; the unconstrained lift remains open and should be stated more bluntly.

# Major Issues

- **M1** (`sections/04_proofs.tex` / Thm. 3.2(i), $k = 3$ remainder): The constant $48$ in $\|F_{R_3}\|_{L^1} \le 48 \prod (\max(4L_b^2, 1)\kappa_b)^{1/3}$ is obtained by chaining the reverse HL inequality, the $1/4$-primitive bound, and Hölder, but the precise origin of the numerical factor $48$ is not expanded in the extracted proof fragment. Fix: insert the intermediate inequality after (6) that produces the factor $48$.
- **M2** (`sections/04_proofs.tex` / Lemma 4.1(ii) global $L^\infty$ bound): The reduction "shift the ramp toward the origin only decreases the integral" is correct for the lower bound on $\kappa$, but the argument that one may assume $-H_n \le x_n \le 0$ without losing the worst-case constant needs a short justification that the weight $w$ is radially increasing. Fix: add one sentence invoking the radial monotonicity of $w$ on $[0, \infty)$.
- **M3** (Thm. 3.9(iii)): The three-regime lift is correctly stated, yet the abstract and introduction still give the impression that the block-to-summand transfer is essentially settled. Fix: add a one-sentence open-problem paragraph flagging the unconstrained arbitrary-$m$ lift.

# Minor Issues & Notation Discrepancies

- **m1** (`sections/03_main_results.tex:29`): Add a parenthetical reminder that $L_b \le (2\pi c_0)^{-1/2}$ to help the reader track the dependence on $c_0$.
- **m2** (`sections/02_setup.tex:24` and Tonelli bound (1)): Short justification via $|F_U - F_V| \le \mathbb{P}(U > x) + \mathbb{P}(V > x)$ is correct.
- **m3** (Lean / `CoreLemmas.lean`): The seven zero-`sorry` lemmas correctly cover the weight inequalities and the five algebraic balancing steps; keep the disclosure in Acknowledgments.
- **m4** (`docs/lit_matrix.md` / Mattner 2024): Citation of Thm. 3.2 and Lem. 4.5 is precise.

# Typos

- **T1** (`sections/01_intro.tex:6`): Standardize "Bergström".
- **T2** (`sections/03_main_results.tex:table`): Table caption is accurate; $k = 3$ interval `[1/2, 3/4] (open)` could be kept compact.

# Verification Summary

Line-by-line check of Lemma 3.1, Lemma 4.1, Theorem 3.2, Theorem 3.6, Theorem 3.7, Proposition 3.8, and Theorem 3.9 completed. No missing prior work that would render the main results trivial was found. The paper is ready for publication after M1--M3 are addressed.
