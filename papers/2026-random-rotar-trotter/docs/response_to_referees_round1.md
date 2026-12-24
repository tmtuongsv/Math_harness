# Response to Preliminary Editorial Evaluation — Round 1

**Journal:** *Modern Stochastics: Theory and Applications* (MSTA)  
**Manuscript:** *Non-asymptotic bounds for the random Rotar central limit theorem via Trotter operators*  
**Author:** Tran Manh Tuong  

---

## Cover Note to the Editor

Dear Editor,

Thank you very much for your preliminary evaluation of our manuscript *"Non-asymptotic bounds for the random Rotar central limit theorem via Trotter operators"* and for clearly stating the conditions under which a revised version may be sent out for external review.

We have thoroughly revised the manuscript to address every point in your evaluation:

1. **Direct, quantitative justification of the role of $|F_j - \Phi_j|$ versus Lemma 3.1:** Lemma~3.1 (now titled *"Bulk variance budget"*) is used *only* on the bulk region $|u| \le \varepsilon B_m$ and to guarantee integrability of the integration-by-parts integrand. The Rotar functionals $\mathcal{R}_m(\varepsilon)$, $\kappa_m$, and $\rho_j^*$ retain the exact difference $|F_j - \Phi_j|$ throughout, and that is precisely what allows dropping Feller's condition. We now state this division of labor upfront in the **Introduction** (immediately before contribution~(i)) and prove a new quantitative separation result (**Proposition~3.2**, immediately after Lemma~3.1) showing that replacing $|F_j - \Phi_j|$ by a tail sum collapses the condition back to Lindeberg and Feller, whereas on our non-Feller Example~3.12 one has $\mathcal{R}_m(\varepsilon) \to 0$ and $\kappa_m \to 0$ while both the Lindeberg quantity and the tail-sum replacement remain uniformly bounded away from zero.
2. **Condensed, formula-free abstract:** The Abstract has been shortened to **91 words** of plain, formula-free prose (with technical Lean~4 and variance-clock Anscombe details moved out of the Abstract into the body).
3. **Manuscript length:** We tightened the exposition, removed duplicated displays between Section~4 and Appendix~A, and condensed remarks and captions without sacrificing rigor, bringing the manuscript to **22 pages** in 11pt `amsart` (below the 25-page ceiling).
4. **Additional polish:** We clarified the $W_1$ leading-term derivation in Proposition~3.9(b) ($2 \cdot r^2/(2\sqrt{2\pi}) = r^2/\sqrt{2\pi}$), formatted $\frac{1}{2}\mathbb{E}|X_n/\sigma_n|$ unambiguously in Remark~3.11, corrected the lemma cross-references in Section~1 and Remark~4.1 (`Lemmas 3.1, 3.3, 3.4, and 3.6`), and softened the wording comparing with the hypotheses of Hung~(2023).

We hope that the revised manuscript now meets the editorial standards of *Modern Stochastics: Theory and Applications* and can be sent out for peer review.

Sincerely,  
Tran Manh Tuong  
Faculty of Data Science, University of Finance -- Marketing, Ho Chi Minh City, Vietnam

---

## Point-by-Point Response

### Item `E1-1` (Role of distribution-function proximity vs. Lemma 3.1)

- **Editorial comment:** *"On the other hand, the point of the estimates is unclear, because in Lemma 3.1, the proximity of the distribution functions plays no role—the difference can simply be replaced by a sum. Consequently, the proximity of the distribution functions also plays no role in any of the results based on this lemma. So, what is the purpose of the paper?"*

- **Response:** We thank the Editor for pinpointing this crucial exposition gap. In plain terms: **Lemma~3.1 is used only on the bulk region $|u| \le \varepsilon B_m$ and to guarantee integrability of the integration-by-parts integrand; the Rotar functionals $\mathcal{R}_m(\varepsilon)$, $\kappa_m$, and $\rho_j^*$ retain the exact difference $|F_j - \Phi_j|$, and that is precisely what permits dropping Feller's condition.**

  More specifically:
  1. **Strictly auxiliary bulk role of Lemma~3.1 (*Bulk variance budget*):** Lemma~3.1 (`\ref{lem:rotar_global_bound}`) bounds $|F_X - \Phi_\sigma|$ by a tail sum solely to obtain (i) integrability $H_t' \Delta_Y \in L^1(\mathbb{R})$ in~\eqref{eq:ibp_exact}, (ii) the unit normalization $0 \le \mathcal{R}_m(\varepsilon), \kappa_m \le 1$, and (iii) a coarse $L^1$-budget bound ($\sum_{j=1}^m \sigma_j^2 / B_m^2 = 1$) on the **bulk region** $|u| \le \varepsilon B_m$ in Lemma~3.3 and Lemma~3.4(a), where smallness comes from $\varepsilon$ or $\omega(g''; \varepsilon) \to 0$ rather than from $|F_j - \Phi_j|$.
  2. **Quantitative separation (new Proposition~3.2):** Immediately following Lemma~3.1, we now prove **Proposition~3.2** (`\ref{prop:proximity_separation}`), which defines the tail-sum replacement $\mathcal{R}_m^{\mathrm{sum}}(\varepsilon)$ obtained by replacing $|F_j - \Phi_j|$ with $(1-F_j)+(1-\Phi_j)$ ($u>0$) and $F_j + \Phi_j$ ($u<0$) and establishes:
     - *(a) Collapse to Lindeberg--Feller:* $\frac{3}{8}(L_m(2\varepsilon) + L_m^*(2\varepsilon)) \le \mathcal{R}_m^{\mathrm{sum}}(\varepsilon) \le \frac{1}{2}(L_m(\varepsilon) + L_m^*(\varepsilon))$ for every $m$ and $\varepsilon > 0$. Thus $\mathcal{R}_m^{\mathrm{sum}}(\varepsilon) \to 0$ ($\forall \varepsilon > 0$) is *equivalent* to Lindeberg's condition and therefore forces Feller's condition $r_m := B_m^{-2}\max_{1\le j \le m}\sigma_j^2 \to 0$.
     - *(b) Strict separation on Example~3.12:* On the non-Feller sequence of Example~3.12 ($r_m = 1/2$ for all $m \ge 2$), $\mathcal{R}_m(\varepsilon) \to 0$ and $\kappa_m \to 0$ for every $\varepsilon > 0$, whereas $\liminf_{m\to\infty} L_m(\varepsilon) \ge \frac{1}{2}\mathbb{E}[Z^2 \mathbf{1}_{\{|Z| > \sqrt{2}\varepsilon\}}] > 0$ and $\liminf_{m\to\infty} \mathcal{R}_m^{\mathrm{sum}}(\varepsilon) \ge \frac{1}{2}\mathbb{E}[(Z^2 - 2\varepsilon^2)_+] > 0$. Furthermore, any exact Gaussian summand $X_j \sim \mathcal{N}(0, \sigma_j^2)$ contributes identically $0$ to $\mathcal{R}_m(\varepsilon)$, $\kappa_m$, and $\rho_j^*$, but contributes $\frac{\sigma_j^2}{B_m^2}\mathbb{E}[(Z^2 - \varepsilon^2 B_m^2/\sigma_j^2)_+] > 0$ to $\mathcal{R}_m^{\mathrm{sum}}(\varepsilon)$.

- **Changes made:**
  - Added a dedicated upfront paragraph in **Section~1 (Main contributions)** immediately before contribution~(i) explaining the bulk-budget vs.\ tail-difference division of labor.
  - Renamed Lemma~3.1 (`\ref{lem:rotar_global_bound}`) from *"Global variance bound"* to *"Bulk variance budget"*.
  - Added **Proposition~3.2** (`\ref{prop:proximity_separation}`, Section~3, with complete proof in Section~4) giving the quantitative Lindeberg--Feller equivalence of $\mathcal{R}_m^{\mathrm{sum}}(\varepsilon)$ and the strict non-Feller separation on Example~3.12.

---

### Item `E1-2` (Condense the abstract and remove all formulas)

- **Editorial comment:** *"...condenses the abstract, and removes the formulas from the abstract..."*

- **Response:** We condensed the Abstract to **91 words** of plain, formula-free prose, removing all mathematical symbols/formulas as well as implementation details (Lean~4 and variance-clock Anscombe terminology).

- **Changes made:** Rewrote `\begin{abstract}` in `manuscript/main.tex` (p.~1).

---

### Item `E1-3` (Shorten the article to at most 25 pages)

- **Editorial comment:** *"...shortens the article to 25 pages..."*

- **Response:** Even with the addition of Proposition~3.2 and its full proof, the revised manuscript is **22 pages** in 11pt `amsart` (comfortably below the 25-page ceiling) with zero errors, zero undefined references, and zero overfull boxes.

---

### Item `E1-4` (Additional mathematical and editorial refinements)

- **Cross-references:** Fixed `Lemmas 3.1--3.4, Lemma 3.6` (which previously bridged over item 3.2) to `Lemmas 3.1, 3.3, 3.4, and 3.6` in Section~1 (contribution~(v)) and Remark~4.1.
- **Clarity of formulas:** Made the intermediate step $2 \cdot \frac{r^2}{2\sqrt{2\pi}} = \frac{r^2}{\sqrt{2\pi}}$ explicit in the proof of Proposition~3.9(b) (`04_proofs.tex`) and wrote $\frac{1}{2}\mathbb{E}|X_n/\sigma_n|$ unambiguously in Remark~3.11 (`03_main_results.tex`).
- **Comparison phrasing:** Softened the wording in Section~1 describing the hypotheses of Hung~\cite[Theorems~3.2--3.3]{hung2023rotar} to *"these hypotheses bound $B_n$ and therefore exclude the standard regime $B_n \to \infty$"*.
