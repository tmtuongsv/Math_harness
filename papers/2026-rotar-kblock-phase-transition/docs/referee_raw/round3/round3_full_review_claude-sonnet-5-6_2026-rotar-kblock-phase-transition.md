<!-- referee-round: 3 -->
<!-- referee-pack-hash: c93cf18bc706b257 -->
<!-- referee-model: claude-sonnet-5-6 -->

# External Referee Report — Round 3 (`claude-sonnet-5-6`)

# Overall Verdict

**Minor Revision.** I found no error that breaks a stated theorem: the main inequalities, exponents and headline constants survive a line-by-line check. What remains are a few incorrect or loose intermediate statements, one false statement in the attribution ledger with a related imprecise citation in the introduction, and presentation points.

# Editor Assessment

**Novelty.** The strongest item is the $W_1$ ladder $\min((k+1)/4,1)$ with linear saturation at $k=3$ (Theorem 3.2). Its proof (finite differences, $\mathbb{E}\min_b|\delta_b|$, countermonotone rearrangement against $\mathbb{P}(w(\tilde V_b)\le s)\le 2L_b\sqrt{s}$) is short, self-contained and, to my knowledge, not a rescaling of a known theorem. Theorem 3.6 is a neat zero-log argument. My searches turned up no prior statement of the $W_1$ ladder, but they were brief and do not establish priority.

**Triviality check.** Three items carry less weight than the others, and the text should not let the reader think otherwise.

- Theorem 3.6 does not improve the $k=2$ *exponent* over the Mattner baseline (Proposition 3.4). Its gain is the geometric-mean form when $\kappa_1\ll\kappa_2$. The paper says this; the abstract could say it too.
- Theorem 3.7 is the only place where the Kolmogorov exponent exceeds $1/2$, and only for $k\ge4$. It follows from Theorem 3.2 at $j=3$ and Theorem 3.6 by one smoothing induction. The exponents are not claimed optimal.
- Theorem 3.9(ii) is a fairly standard truncation reduction to Bikelis' bound.

**Scope.** The sharp results concern $\tilde\kappa_{m,\mathrm{blk}}$, which depends only on the $k$ block sums. They are in substance results about $k$ independent summands. They reach $\tilde\kappa_m$ only in regimes (a)–(c). The manuscript discloses this clearly, and I see no overclaiming on it.

**Companion dependence.** `tran2026sharp` is a recent single-author preprint. Indexing pages for arXiv:2612.31053 show an abstract consistent with the manuscript on the exponents $(1/4,1/2)$, the constant $\sqrt8$, the bound $\tilde\kappa_m^{k/(3k+1)}$ and the ceiling $\min(k/4,1)$. I did not read the paper itself, so I could not check the attributed conjecture or any theorem statement. No main proof here appears to rest essentially on it (see m4). An editor should still make sure the referees receive the companion and that the overlap in the lower-bound constructions is acceptable.

**Venue fit.** Suitable for a specialised probability journal (e.g. *Theory Probab. Math. Statist.*, *J. Theoret. Probab.*, *ALEA*). I would not aim at a top general probability journal while the finite-$k$ Kolmogorov exponents for $k\ge3$ and the block lift are open.

# Major Issues

None found.

# Minor Issues & Notation Discrepancies

- **m1** (`docs/lit_matrix.md`, attribution ledger, row `mattner2024` Lem 4.5): **The recorded statement is false.** It asserts $\Delta(P_1*P_2,Q_1*Q_2)\le 2\sqrt{L_1L_2W_1(P_1,Q_1)W_1(P_2,Q_2)}$ whenever $P_i\le_{\rm st}Q_i$. Counterexample: $P_2=Q_2$, $P_1=\mathcal N(-1,1)$, $Q_1=\mathcal N(0,1)$. The right side is $0$ and the left side is positive. The bilinear bound controls the *remainder* $F_{(P_1-Q_1)*(P_2-Q_2)}$ from above, not $\Delta(P_1*P_2,Q_1*Q_2)$. No proof in the manuscript uses it, but the ledger must be corrected.

- **m2** (`01_intro.tex:8`, `03_main_results.tex:63`): In arXiv:2210.04060v3, Lemma 4.5 is stated for *extreme points* of the sets $\{P\le_{\rm st}R,\ \|F_P-F_R\|_1\le\varepsilon\}$. The extension to all stochastically ordered laws comes from the later steps of the proof of Theorem 3.2 (Bauer maximum principle). The bound is also one-sided. Please say what is bounded (the signed convolution remainder, from above) and cite "Lemma 4.5 together with the proof of Theorem 3.2". Check this against the published TPMS numbering.

- **m3** (`docs/lit_matrix.md`, row Thm 3.2): The ledger uses $\|f\|_*=\tfrac12(\|f\|_1+|\int f|)$. My automated reading of arXiv v3 showed the plain $L^1$ norm, and I could not resolve the placement of the factor $2$. Please verify against the published version. Proposition 3.4 is unaffected: it uses only $(\sqrt{L_0W_1}+\sqrt{L_0W_1})^2$, which is weaker than either form.

- **m4** (`02_setup.tex:59`; used in Theorem 3.2(ii) and Proposition 3.5): $\kappa_1(Y_r,Z)=\Theta(r^4)$ is only cited. It takes two lines, which would make the lower bounds self-contained. Upper bound: $F_{Y_r}=\Phi$ outside $[-2r,2r]$ and $|F_{Y_r}-\Phi|=O(r)$ inside. Lower bound: for $|x|<\sigma_r$ one has $F_{Y_r}(x)=1/2$, so $|F_{Y_r}(x)-\Phi(x)|\ge\phi(1)|x|$, and $\sigma_r^2\ge r^2/3$.

- **m5** (`04_proofs.tex:402-405`): The intermediate inequality is wrong as written. With the two-sided events $\{|S_m/B_m|>|x|\}\cap E$ and $\{|\bar S|>|x|\}\cap E$, Tonelli gives $\int_{\mathbb R}|x|\,\mathbb P(|S|>|x|,E)\,dx=\mathbb E[S^2\mathbf 1_E]$, not $\tfrac12\mathbb E[S^2\mathbf 1_E]$. The displayed conclusion with factor $\tfrac12$ is correct if one uses one-sided events: $\{S>x\}$, $\{\bar S>x\}$ for $x>0$ and $\{S\le x\}$, $\{\bar S\le x\}$ for $x<0$. Replace the two-sided events. The constant $49/32$ then stands.

- **m6** (`04_proofs.tex:220`, parenthetical): The cell count is not justified for $1/8<h_b\le1/4$. An interval of length $1/2$ is only guaranteed $\lfloor 1/(2h_b)\rfloor-1$ complete cells, which can be smaller than $1/(4h_b)$ (for $1/(2h_b)=2.9$ the guarantee is $1$ against a claimed $1.45$). Require $m\ge256$ ($h_b\le1/8$), or weaken the constant. The $\Omega(m^{-1/2})$ conclusion is unaffected.

- **m7** (`04_proofs.tex:56`): The translation argument in Lemma 4.1(ii) is worded loosely. An interval $[x_n,x_n+H_n]$ with $0<x_n<H_n$ does not lie "outside $[-H_n,H_n]$". State instead that $x\mapsto\int_0^{H}w(x+t)(1-t/H)\,dt$ is nondecreasing on $[0,\infty)$ and nonincreasing on $(-\infty,-H]$, so its minimum is attained on $[-H,0]$. Drop "strictly".

- **m8** (`04_proofs.tex:461`): In regime (c), say that (a) is applied to $|\mathcal N_b|+1\le M_{\mathrm{blk}}+1$ summands, so the constant involves $C_{\mathrm{sub},2}^{\lceil\log_2(M_{\mathrm{blk}}+1)\rceil}$.

- **m9** (`03_main_results.tex:38`, Remark 3.3; `01_intro.tex:6`): Balancing two *upper* bounds shows what this particular estimate yields, not that the method cannot do better. Write "this estimate yields only the exponent $2k/(6k+1)$" instead of "stalls", or add a matching lower bound for the smoothed quantity.

- **m10** (notation): (i) $\delta_b$ is the quantile difference in Section 4.3 but a characteristic-function difference in Remark 3.3, and `docs/notation.md` records only the first. (ii) $D_j$ in Theorem 3.9(ii) and (iv) is not defined for summands (only $D_b$ for blocks and $D_1$ in Lemma 4.4). (iii) $\gamma$ denotes both an exponent and Gaussian laws ($\gamma_b=Q_b$, $\gamma_h$); drop the duplicate $\gamma_b$. (iv) $C_0$ and $c_0$ are easy to confuse.

- **m11** (`01_intro.tex:25-27`, Table 1): The column headed "$\Delta$ baseline (Prop. 3.4)" has a $k=1$ entry, but Proposition 3.4 requires $k\ge2$. Footnote its source.

- **m12** (`docs/proof_map.md`, row Theorem 3.7): The description is stale ("$k=4$ bound"); the theorem covers all $k\ge4$. The row should also list `kolmogorov_recursion_balance`.

- **m13** (`references.bib`, `bikelis1966`): The journal page gives volume 6, issue 3, pp. 323–346, consistent with the entry apart from the missing issue number. I believe the 1966 journal title was *Litovsk. Mat. Sb.* (*Lietuvos Matematikos Rinkinys*) rather than *Lith. Math. J.*; please check.

- **m14** (`main.tex:18`): The abstract is very long and dense. Consider moving the recursion values and the subadditivity details to the introduction.

# Typos

- **T1** (`04_proofs.tex:204`): Markdown `**no**` appears literally in the PDF (p. 13). Use `\emph{no}` or plain "no".
- **T2** (`references.bib`, `ulyanov1977`; PDF ref. [16]): "in R" prints as "in r". Use `in {$\mathbb{R}$}` or `{R}`.

# Verification Summary

**Checked by hand, no error beyond those listed**

- Lemma 3.1: all regions and the equality cases.
- Lemma 4.1: peak bound, ramp minimisation ($1/36$), $36\sqrt{2\pi}<192$, and the $W_1$ balance.
- Lemmas 4.2 and 4.3.
- Theorem 3.2(i): finite-difference representation, rearrangement, layer-cake identity, prefactors $48$ and $8\sqrt3\,192^{1/12}$.
- Theorem 3.2(ii): surgery lower bound via atom jump and Lipschitz continuous part; proper-subset $O(r^5)$ bound (the stated constant is valid, with slack); Rademacher arrays.
- Theorem 3.6: both cases, tile overlaps, mid-range cancellation of $\delta_*$, tail sums.
- Theorem 3.7: smoothing inequality (7), induction, Stieltjes integration by parts, closed form of $e_k$.
- Propositions 3.4, 3.5 and 3.8.
- Lemma 4.4 and Theorem 3.9(i)–(iv), including the scaling inequality $w(x/\sqrt{\Theta})\le\Theta^{-1}w(x)$ and the iterated limit.

**Numerical spot-checks (my own script, grid or random sampling, not proofs)**

| Quantity | Result | Manuscript |
|---|---|---|
| $C_{\mathrm{gc},1}$ | $3.15237$ | $\approx3.1524$ |
| $5+2\sqrt{2/\pi}$ | $6.59577$ | $\approx6.596$ |
| $1+2(2\phi(0)-2\phi(1)+\bar\Phi(1))$ | $1.9451967314$ | $>1.9451967$ |
| Minimum of the ratio in (3), random pairs | $0.25000$ | $1/4$ |
| Maximum of the ratio in (2), random pairs | $2.00000$ | $2$ |

For the two-point-plus-Gaussian example of Theorem 3.9(iv), the ratio at $\varepsilon=0.01$ is $1.757$ at $q=10^{-7}$. This agrees with the finite-$\varepsilon$ prediction $\approx1.945/(1+1.064\sqrt{\varepsilon})=1.758$. Convergence to $1.945$ is slow in $\varepsilon$, which is harmless for a limit statement.

**Citations**

- Mattner: arXiv v3 read in part, through automated extraction.
- Jonas–Mattner: the remark that an auxiliary inequality in Senatov (1980) is wrong appears in the arXiv version.
- Bikelis: bibliographic data only. I did not check the statement of Theorem 1 against the paper.
- Companion preprint: abstract only, from indexing pages.
- Other DOIs: not checked.

**Lean and scripts.** I read `CoreLemmas.lean` and `Definitions.lean`. The definitions and the two Lemma 3.1 statements match the manuscript; the other lemmas are scalar algebraic steps, as disclosed. I did not compile the module. `verify_core_lemmas.py` was not in the pack, so its recorded PASS is unverified.
