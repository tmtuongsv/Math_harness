# Journal Preliminary Evaluation — Round 1 (Modern Stochastics: Theory and Applications)

- **Journal:** *Modern Stochastics: Theory and Applications* (MSTA / VMSTA)
- **Manuscript Title:** *Non-asymptotic bounds for the random Rotar central limit theorem via Trotter operators*
- **Decision Date:** 2026-12-16
- **Decision:** Preliminary evaluation — not suitable in current form; resubmission invited for external review subject to addressing the editorial comments below.

## Verbatim Editorial Comments

> On one hand, the author's considerations seem interesting. On the other hand, the point of the estimates is unclear, because in Lemma 3.1, the proximity of the distribution functions plays no role—the difference can simply be replaced by a sum. Consequently, the proximity of the distribution functions also plays no role in any of the results based on this lemma. So, what is the purpose of the paper? However, if the author manages to provide a very convincing justification for this point, shortens the article to 25 pages, condenses the abstract, and removes the formulas from the abstract, then the resubmitted version of the article can be sent out for review.

## Parsed Action Items

| ID | Category | Comment Summary | Planned Action |
| :--- | :--- | :--- | :--- |
| `E1-1` | Major (Conceptual) | Clarify why the proximity $|F_j(u) - \Phi_j(u)|$ plays an essential, irreplaceable role in the main theorems despite Lemma~\ref{lem:rotar_global_bound} bounding $|F_X - \Phi_\sigma|$ by a sum via the triangle inequality. | Add a dedicated `Remark` (`rem:role_of_proximity`) immediately after Lemma~\ref{lem:rotar_global_bound} (and reinforce in Section~\ref{sec:intro}) explaining the sharp division of labor: Lemma~\ref{lem:rotar_global_bound} is used *only* as a coarse $L^1$-budget/integrability bound (for the bulk region $|u|\le \varepsilon B_m$, where smallness comes from $\varepsilon$ or $\omega(g'';\varepsilon)$, and for $H_t'\Delta_Y \in L^1$), whereas the main bounds in $\mathcal{R}_m(\varepsilon)$, $\kappa_m$, $\rho_j^*$ retain the exact difference $|F_j - \Phi_j|$. Contrast explicitly with replacing $|F_j-\Phi_j|$ by a sum (which recovers Lindeberg and forces Feller's condition $\max_j \sigma_j^2/B_m^2 \to 0$) and note that any exact Gaussian summand contributes $0$ to $\kappa_m$ regardless of how large $\sigma_j^2/B_m^2$ is (cf. Examples~\ref{ex:nonfeller}--\ref{ex:stopping_time}). |
| `E1-2` | Minor (Formatting) | Condense the abstract and remove all mathematical formulas from the abstract. | Rewrite `\begin{abstract}` in `manuscript/main.tex` as concise (~110 words), completely formula-free English prose (zero `$...$` or LaTeX math symbols). |
| `E1-3` | Minor (Length) | Shorten the manuscript to at most 25 pages (author target: ~23 pages). | Trim redundant prose, duplicate displays (e.g., between Section 4 and Appendix A), and verbose captions/remarks across Sections 1–5 and Appendix A without altering any theorem statement or dropping proof rigor. Target ~23 pages in `amsart` (ensuring comfortable margin below 25 pages). |
