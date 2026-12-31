<!-- idea-pack-slug: 2026-dunkl-hardy-symmetry-breaking -->
<!-- idea-round: 1 -->
<!-- idea-pack-hash: d2d130725bee -->
<!-- reviewer-role: blind_novelty -->
<!-- reviewer-model: Claude Sonnet 5.6 -->

## 1. Blind Verdict

**`PARTIALLY KNOWN`**

I found no false theorem, but Theorem 2 and the equivalence in Theorem 3 are already published under the stronger hypothesis $V'\le 0$, and most of the rest follows in a few lines from standard $h$-harmonic analysis. The apparently new content is the threshold $rV'\le\alpha_{\rm crit}V$ with $\alpha_{\rm crit}=(d_k-1)/\|M_k\|_{\rm op}$, its separation from the positivity threshold $rV'\le V$, and possibly Theorem 3(3); these are neat, but not deep.

*Method note:* the author's bibliography was not shown to me. The prior art below comes from memory and from a few web searches of my own. "Not located" means only that those searches did not find it.

## 2. Independent Prior-Art Recognition

### 2.1 The closest paper (read in full)

D. T. Nguyen, P. V. Nguyen, H. T. T. Pham, *Hardy inequalities with Bessel pair for Dunkl operator*, Adv. Nonlinear Stud. **25** (2025), 1127–1141, doi:10.1515/ans-2023-0198 (open access).

| Their result | Candidate counterpart | What the candidate adds |
|---|---|---|
| Theorem 1.1: Bessel pair $(r^{d_k-1}V,r^{d_k-1}W)$ gives $\int V\lvert\nabla_k u\rvert^2-\int W\lvert u\rvert^2\ge\int V\lvert\varphi\,\mathcal R(u/\varphi)\rvert^2$ on $B_R\setminus\{0\}$ if $V'\le0$ | Theorem 2 | Allows $rV'\le\alpha_{\rm crit}V$; adds the defect term $\Phi_V$; shells |
| Theorem 1.2: (A) $\Leftrightarrow$ (B) $\Leftrightarrow$ (C) if $V'\le0$, with $W$ of either sign | Theorem 3(1)⇒(2) | Weakens $V'\le0$ to $rV'\le\alpha_{\rm crit}V$ and proves the converse |
| Inequality (2.1) and Lemma 2.1 in the proofs | Lemma 1 | Exact identity instead of a one-sided bound |

This paper must be cited and compared line by line. Any presentation of the Bessel-pair inequality or of the symmetrization principle as new would be rejected. The honest claim is: *"we replace $V'\le0$ by the optimal condition $rV'\le\alpha_{\rm crit}V$."*

### 2.2 Other prior art

- **A. Velicu**, *Hardy-type inequalities for Dunkl operators…*, arXiv:1901.08866 (Commun. Contemp. Math.). Sharp unweighted Dunkl–Hardy inequality and $h$-harmonic improvements. Covers $\alpha=0$ in Theorem 4(2).
- **J. Wang**, *$L^p$ Hardy's identities and inequalities for Dunkl operators*, Adv. Nonlinear Stud. **22** (2022), 416–435. Bessel-pair identities for $G$-invariant $u$ (as reported in the 2025 paper above).
- **Dao, Duy, Lam, Nguyen**, *Hardy–Sobolev inequalities with Dunkl weights*, Acta Math. Vietnam. **48** (2023). Identities for $\nabla$ and $\mathcal R$ with weight $h_k$ (same source).
- **Duy, Lam, Lu**, J. Geom. Anal. **32** (2022), on $p$-Bessel pairs. Symmetrization principle for the ordinary gradient with monomial weights.
- **Ghoussoub–Moradifam**, Math. Ann. **349** (2011). Bessel pairs.
- **Anoop–Parui**, Collect. Math. **70** (2019). Hardy inequality for the Dunkl gradient.
- *Sharp Hardy–Rellich type inequalities associated with Dunkl operators*, arXiv:2001.00857. Uses the same spherical decomposition.
- **Dai–Xu**, *Analysis on h-harmonics and Dunkl transforms*; **Dunkl** (1989); **Rösler**'s lecture notes on Dunkl operators. Polar form of $\Delta_k$ and $\lambda_n=n(n+d_k-2)$.
- The $V\equiv1$ identity $\int\lvert\nabla_k u\rvert^2=\int\lvert\nabla u\rvert^2+\text{(nonnegative reflection jumps)}$ and the Markov property of the Dunkl heat semigroup are classical (Rösler–Voit on Dunkl–Markov processes; Velicu on Dunkl Sobolev inequalities) `[UNVERIFIED — CHECK exact statements]`.

### 2.3 Statement by statement

| Statement | Status |
|---|---|
| Lemma 1 | Standard computation; a sharpening of (2.1) in the 2025 paper |
| Theorem 1 | Not located as stated; elementary representation theory |
| Theorem 2 | Known for $V'\le0$; the extension is immediate from Lemma 1 |
| Theorem 3(1)–(2) | Sufficiency known for $V'\le0$; sharp condition and converse not located |
| Theorem 3(3) | Not located |
| Theorem 4(1) | Not located for general $V$; elementary |
| Theorem 4(2) | $\alpha=0$ known; general $\alpha$ is separation of variables plus 1D Hardy/Poincaré |
| Theorem 4(3) | Explicit computation for the product group |

## 3. Theorem-by-Theorem Triviality & Counterexample Audit

### Lemma 1: correct; a three-line proof exists

For $G$-invariant $V$ one has $T_j(Vf)=VT_jf+(\partial_jV)f$. The Euler identity is $\sum_j x_jT_j=r\partial_r+S_k$. Integrating by parts,
$$\int V\lvert\nabla_ku\rvert^2d\mu_k=-\int V\bar u\,\Delta_ku\,d\mu_k-\int\frac{V'}{r}\,\bar u\,(r\partial_r+S_k)u\,d\mu_k .$$
The polar form of $\Delta_k$ and one radial integration by parts give the joint diagonalization. The jump formula is the same identity written with $\langle(1-\sigma_\alpha)u,u\rangle=\tfrac12\lVert u-u\circ\sigma_\alpha\rVert^2$. A referee who sees this will not accept Lemma 1 as a main result.

I checked the $N=1$ odd mode by hand: the angular coefficient is $2k(V/r^2-V'/r)$, as predicted.

Side conditions:
- For $k_\alpha>\tfrac12$, elements of $H^1_{k,0}$ may jump across the mirror $\alpha^\perp$. Define $\nabla u$ there as the gradient off the mirrors and say why the splitting survives completion. It does, since both pieces are controlled by the Dunkl norm.
- For $V\in AC_{\rm loc}$, justify absolute convergence by the uniform bound in $r$ on $\sum\lambda_n\lvert u_{n,\chi,j}(r)\rvert^2$.

### Theorem 1: correct; essentially trivial

- Part 1 is Schur's lemma plus a trace.
- Part 2 has a very short proof. $\mathcal P_n$ sits inside the degree-$n$ polynomials, hence inside the $G$-module $(\mathbb R^N)^{\otimes n}$. For commuting signs, $1-\prod_i\varepsilon_i\le\sum_i(1-\varepsilon_i)$. So
$$1-\sigma_\alpha^{\otimes n}\le\sum_{i=1}^n(1-\sigma_\alpha)^{(i)},\qquad S_k\big|_{(\mathbb R^N)^{\otimes n}}\le\sum_{i=1}^n M_k^{(i)}\le n\lVert M_k\rVert_{\rm op}.$$
- Part 3 follows from $\lambda_n/n=n+d_k-2$, which is strictly increasing, with equality attained on linear functions.

No counterexample. The edge cases $N=1$, $V_0\ne\{0\}$ and reducible $R$ are consistent. Irreducibility is not needed for the main formula. This is a good proposition, not a "Universal Spectral Theorem".

### Theorem 2: correct; incremental

- $\Phi_V\equiv0\iff rV'\le\alpha_{\rm crit}V$ is the definition of $\alpha_{\rm crit}$ rewritten.
- State the Bessel-pair convention, i.e. $(r^{d_k-1}V\varphi')'+r^{d_k-1}W\varphi=0$.
- **"Sharp" is not supported.** No optimality is asserted. $\Phi_V$ takes the worst mode separately at each $r$, so when the minimizing mode changes with $r$ the bound need not be optimal. The sharp criterion is the family of mode-wise 1D inequalities.

### Theorem 3(1)–(2): correct, including the $C_c^\infty$ quantifier

(B) $\Leftrightarrow$ (C) always holds, mode by mode. The only content is (C) $\Rightarrow$ (A). For necessity, the paper needs an explicit $W$. One construction: let $p=r^{d_k-1}V$, let $g\ge0$ be smooth, with a single nondegenerate zero at a bad point $r_0$ and $g\equiv1$ outside a compact set, and put $\varphi_n=e^{-ng}$. Then
$$W_n=-\frac{(p\varphi_n')'}{p\,\varphi_n}=\frac{n(pg')'}{p}-n^2g'^2\in C_c((r_1,r_2)).$$
The radial inequality holds by Picone. A cut-off of $\varphi_n$ violates the bad-mode inequality for large $n$. Since $V$ is only $C^1$, replace $W_n$ by a $C_c^\infty$ minorant that is uniformly close to it.

A compactly supported $W$ is not automatic here, so do not leave this step to "choose a suitable $W$".

### Theorem 3(3): true by my argument, but badly stated

**Defects.**
1. $R$ and $k$ are not quantified. For $k\equiv0$ no weight can violate (1).
2. "violating $\max(rV'/V)>\alpha_{\rm crit}$" says the opposite of what is meant. Read literally it means $\max\le\alpha_{\rm crit}$, and the claim becomes vacuous. Write "violating (1), that is, $\max rV'/V>\alpha_{\rm crit}$".

**Proof sketch** (works for any $R$, $k\not\equiv0$, $N\ge2$ and any shell).
- Take $rV'/V=\eta$, a smooth bump of height $A>\alpha_{\rm crit}$ and width $\varepsilon$. Then $V\to1$ uniformly as $\varepsilon\to0$.
- Only finitely many modes have $Q_{n,\chi}=V(\lambda_n-\mu_\chi\eta)/r^2$ negative anywhere, and $\int(Q_{n,\chi})_-=O(\varepsilon)$.
- If $W\ge0$ satisfies (C), there is a positive supersolution $\varphi$. Because $(p\varphi')'\le-pW\varphi\le0$, $\varphi$ is concave in $s=\int dr/p$. It therefore has a Harnack constant on compact sets that does not depend on $W$.
- Write $f=\varphi g$. The radial deficit is at least $\int p\,\varphi^2\lvert g'\rvert^2$. A 1D Sobolev estimate, using $Q>0$ on a fixed set outside the bump, absorbs $\int Q_-r^{d_k-1}f^2$ when $\varepsilon$ is small.

This is the least routine point in the package. It also shows that for $W\ge0$ the exact condition on $V$ is **not identified**. The claim is only an existence statement and should not be called "sharpness" of anything beyond the quantifier.

### Theorem 4(1): correct; elementary

Sufficiency: the jump kernel is nonnegative because $\lvert\alpha\rvert^2/\langle\alpha,x\rangle^2\ge r^{-2}$. Necessity: take $k_\alpha>0$, $x_0=r_0\alpha/\lvert\alpha\rvert$, and bumps of opposite sign near $\pm x_0$. Only $\sigma_{\pm\alpha}$ couples the two bumps with opposite signs, so the other roots contribute nothing to $\mathcal E(\lvert u\rvert)-\mathcal E(u)$. The paper should say this explicitly.

Side conditions:
- $\lvert u\rvert\notin C_c^\infty$, so define $\mathcal E$ on Lipschitz functions or on the closure.
- $\mathcal E(\lvert u\rvert)\le\mathcal E(u)$ is the first Beurling–Deny criterion (positivity preservation). "Markovian" also needs the unit contraction and a specified closed form. Both follow from a nonnegative kernel, but must be stated.
- In Regime I, $\mathcal E_{r^\alpha,0}$ reads as Lebesgue measure with $k=0$. Presumably the local part $\int r^\alpha\lvert\nabla u\rvert^2d\mu_k$ is meant. Rename it.
- "Regime III" symmetry breaking is genuine at the level of sharp constants, by comparing the $n=0$ and $n=1$ modes.

### Theorem 4(2): correct; routine

I checked the second expression for $C_{n,\chi}$, the nonnegativity ($\mu_\chi\le 2\gamma_k\le n+d_k-2$ for $N\ge2$; direct for $N=1$), the zero set of $C_{\rm Dunkl}$, the zero mode $\lvert x\rvert^{-2k}\operatorname{sgn}x$, and the shell reduction via $f=r^{-(d_k-2+\alpha)/2}g$, $t=\ln r$. The extremizer claims hold: for $\alpha>\alpha_{\rm crit}$ all minimizing modes are non-trivial isotypic types, so $Y$ has zero $h_k$-mean and changes sign.

Missing:
- "finite-RHS class" is undefined. Specify the function space, since non-attainment depends on it.
- At $C_{\rm Dunkl}=0$ with $d_k-2+\alpha=0$, the homogeneous completion is not a function space. Avoid phrasing that presumes it is.

### Theorem 4(3): correct; an exercise

The minimal degree carrying a parity set $E$ is $\lvert E\rvert$, realized by $\prod_{i\in E}x_i$. Hence
$$C_m(\alpha)-C_{m-1}(\alpha)=d_k+2m-3-2\alpha k_m,$$
and the thresholds follow. At each $\alpha_m$ two degrees tie, and equal $k_i$ give several minimizing sets. Say so.

## 4. Most Surprising vs. Weakest Claim

### (a) Most valuable

**The gap between positivity and symmetry: Theorem 4(1) together with Theorem 1.** Positivity preservation fails exactly past $rV'=V$. Radial reduction survives up to $rV'=\alpha_{\rm crit}V$, which is strictly larger for $N\ge2$. So symmetrization persists where pointwise and rearrangement-type arguments are unavailable. The closed formula $\alpha_{\rm crit}=(d_k-1)/\lVert M_k\rVert_{\rm op}$, attained only on linear modes, makes this clean for every reflection group.

I do **not** think it carries top-journal value: each half has a proof of a few lines. It could support a tidy specialist article whose stated advance over the 2025 paper is the optimal weight condition.

### (b) Weakest

- **Most exposed:** Theorem 2, because a published version covers $V'\le0$ with the same method. The word "Sharp" adds risk.
- **Most incremental:** Theorem 4(3), and Theorem 4(2) as a headline result.
- **Most likely to draw a correction:** the wording of Theorem 3(3).

### What I would change

1. Lead with one theorem: for $V\in C^1$, $V>0$, the symmetrization principle holds for all signed $W$ **iff** $rV'\le\alpha_{\rm crit}V$. Theorem 1 becomes its key lemma.
2. Demote Lemma 1, Theorem 2 and Theorem 4(2)–(3) to lemmas, corollaries and examples.
3. State openly that Theorems 1.1 and 1.2 of Nguyen–Nguyen–Pham are the $V'\le0$ case.
4. To raise the level, attack something separation of variables does not give: a necessary and sufficient condition for $W\ge0$; $G$-invariant non-radial weights; or the $L^p$, Rellich or Caffarelli–Kohn–Nirenberg analogues with $p\ne2$. I have not checked that any of these is open.
