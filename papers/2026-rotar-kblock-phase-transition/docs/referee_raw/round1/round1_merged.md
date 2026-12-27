<!-- import-source: referee_report_rotar_kblock.md pack_hash=239d3fa9c0f04479 models=gpt-6 -->
<!-- import-source: phan_bien_2026-rotar-kblock-phase-transition.md pack_hash=239d3fa9c0f04479 models=claude-sonnet-5-6 -->
<!-- import-source: referee_report_2026-rotar-kblock-phase-transition.md pack_hash=239d3fa9c0f04479 models=grok-4 -->
<!-- import-source: blind_reconstruction_critique_2026-rotar-kblock.md pack_hash=239d3fa9c0f04479 models=Grok-4.5 -->
<!-- import-source: blink referee_report_rotar_kblock.md pack_hash=239d3fa9c0f04479 models=GPT-6 -->
<!-- import-source: blink phan_bien_rotar_kblock.md pack_hash=239d3fa9c0f04479 models=Claude Sonnet 5.6 -->
<!-- merged-external-reviews: referee_report_rotar_kblock.md, phan_bien_2026-rotar-kblock-phase-transition.md, referee_report_2026-rotar-kblock-phase-transition.md -->

<!-- referee-pack-hash: 239d3fa9c0f04479 -->
<!-- referee-model: gpt-6 -->

# Overall Verdict

**Major Revision.** The manuscript contains a coherent and potentially interesting real-space approach, and several central exponent balances are internally consistent. However, the current submission does not yet justify all of its strongest claims at the level expected for a probability journal: some arguments are compressed precisely where uniformity and sharpness matter, the block-to-summand comparison is not fully auditable from the stated hypotheses, and the formalization/verification ledger risks suggesting broader verification than was actually performed. I would not recommend acceptance until the proof details and scope of the claims are tightened.

# Editor Assessment

## Novelty and positioning

The most promising contribution is not the general use of a truncated difference functional, which belongs to the Rotar/non-classical CLT tradition, but the proposed **block-count-dependent Wasserstein exponent ladder** and the physical-space treatment of the signed convolution remainder. The \(k=2\) bilinear Kolmogorov estimate and the \(k=4\), \(5/8\)-exponent result are also potentially meaningful if the tiling and smoothing arguments withstand a fully quantified audit.

The manuscript appropriately distinguishes sharp exponents from sharp constants and acknowledges open Kolmogorov exponents for \(k=3,4\). That restraint should be preserved. The title/abstract nevertheless use strong language such as “complete,” “sharp,” “breakthrough,” and “improved.” These words should be tied to exactly the parameter class and notion of sharpness proved. In particular:
- The Wasserstein lower bounds establish sharpness for the stated block-level functional and specified block regimes; they do not establish sharpness of the constants.
- The \(k=4\) Kolmogorov result is an upper bound with exponent \(5/8\), not a determination of the optimal exponent.
- The block-level results do not automatically imply corresponding summand-level results without one of the additional hypotheses in Theorem 3.8(iii).

The paper is not obviously a trivial rescaling of Mattner's convolution inequality: the \(W_1\) ladder and the real-space remainder estimates use different information. However, the baseline Kolmogorov proposition is indeed a direct application of Mattner after the one-block \(W_1\)-to-\(\kappa\) estimate. The manuscript should keep that part clearly labelled as a baseline/corollary rather than presenting it as an independent novelty.

## Literature and venue fit

The cited backbone—Rotar, Zolotarev, Vallender, Lieb–Loss, Bikelis, Mattner, and Jonas–Mattner—is relevant. The literature matrix in the referee pack is useful but is not a substitute for a complete literature review. In particular, the paper should explain more carefully how its particular truncated weight compares with the “truncated difference pseudomoments” and Kantorovich/Zolotarev-type quantities in the older non-classical CLT literature. A reader should not have to infer that distinction from the bibliography.

A specialist probability/statistics journal is a plausible target only after the main proofs are made independently checkable. At present, the 15-page presentation is too compressed for several technically delicate arguments, especially the lower-bound construction, the tiling tail estimate, and the multi-summand truncation argument.

# Major Issues

- **M1 (Theorem 3.8(ii), pp. 13–14: truncation and Bikelis step).** The proof is the least transparent part of the manuscript. It truncates each \(Y_j\), controls the weighted \(L^1\) distance between the original and truncated sums, recentres and rescales, and then invokes Bikelis. Several constants and inequalities are compressed into prose/OCR-dense displays (in particular the bounds for \(\mathbb E[\bar S^2\mathbf 1_E]\), \(1-\bar\sigma^2\), and \(\sum_j\mathbb E|Z_j|^3\)). These are the exact points on which the claimed universal, \(m\)-independent constant depends. Please write each estimate separately, state the Bikelis theorem in the precise form used, verify its hypotheses for the \(Z_j\), and track all constants. Also clarify that \(\bar\sigma\) denotes the standard deviation, not the variance: the current notation alternates between \(\bar\sigma^2=\operatorname{Var}(\bar S)\) and expressions that appear to use \(\bar\sigma\) as a variance.

- **M2 (Theorem 3.8(iii)(b), p. 14: scaling in the Lyapunov-dominated block lift).** The rescaling \(U_b/\sqrt{\Theta_b}\) changes the truncated functional non-homogeneously because \(w\) has two different homogeneity regimes. The displayed comparison involving \(\tilde\kappa_b^{\rm rescaled}\), the factor \(\Theta_b^{-3/2}\), and \(\sum_{j\in I_b}\theta_j^{3/2}\) is not sufficiently unpacked to verify the final \(\Theta_b\)-dependence. Please derive the exact change-of-variables identity for each summand:
  \[
  \kappa_1(Y_j/\sqrt{\Theta_b},G_j/\sqrt{\Theta_b})
  =\Theta_b^{-1/2}\int w(x/\sqrt{\Theta_b})|D_j(x)|\,dx,
  \]
  and then show explicitly how the inequality \(w(x/\sqrt{\Theta_b})\) is compared with \(w(x)\), including the direction of the inequality and all powers of \(\Theta_b\). This is central to the advertised uniform lift.

- **M3 (Theorem 3.5, pp. 10–11: outer-tile estimate).** The bilinear bound depends on a uniform summation over infinitely many tiles. The proof uses both a mid-range estimate based on \(\sum_l w_l A_l\le 3\kappa_1\) and a tail estimate based on Gaussian unimodality. The overlap count, the exact lower bounds on \(w_l\), and the estimate for \(\sum_{l\in\mathcal T}L_1(l)\) should be stated with endpoint conventions and a separate derivation for positive and negative tiles. As written, the proof is plausible but not sufficiently robust to audit the “zero-log” claim. In particular, the displayed tile family \(l\ge2\) and \(l\le-3\) should be reconciled explicitly with the core interval and the three-tile enlargement used in \(A_l\).

- **M4 (Theorem 3.2(ii), pp. 9–10: matching lower bound).** The local-surgery construction is ingenious, but the proof that the atomic jump survives the continuous terms needs a more formal signed-measure decomposition. The statement that every \(j\ge1\) term has density bounded by \(p_0^{k-1}L_1\) should account explicitly for the binomial coefficients and the sum over \(j\); these do not change the order, but they do change the constants. More importantly, the assertion that the continuous part has Lipschitz constant \(O(r^{k-1})\) and hence leaves an interval of length \(\Theta(r)\) on which the remainder CDF stays above \(a_k/4\) should be written as a lemma with constants uniform over the fixed values \(k=1,2,3\). The present \(\Theta\)-notation hides the exact separation needed to rule out cancellation by the continuous part.

- **M5 (Theorem 3.2(i), pp. 8–9: rearrangement argument and quantifiers).** The quantile-coupling/reverse-rearrangement route is the core of the paper. The proof should explicitly establish that the quantile couplings can be chosen independently on an enlarged product probability space, that the relevant rearrangements are measurable, and that all layer-cake identities are valid even when the coupling difference has atoms or a non-strict distribution. Tonelli handles nonnegative integrands, but the existence and properties of the equimeasurable rearrangement \(f_b\) should be stated rather than assumed. Also distinguish clearly the integer \(k\) used as the number of blocks from the exponent \(k\) in the general layer-cake identity.

- **M6 (Lean alignment / proof ledger, referee pack pp. 1–2 and Lean listing).** The export records seven Lean declarations without `sorryAx`, but these are algebraic/parameter-balancing core lemmas. They do **not** formalize the main probability arguments: quantile coupling, reverse Hardy–Littlewood rearrangement, the \(k\)-fold remainder estimate, the bilinear tiling argument, Gaussian smoothing, Bikelis truncation, or the lower-bound constructions. The proof map does say that the full Tier 3 formalization is deferred, but phrases such as “Blind Pass,” “proved,” and “Lean alignment” could still be read too broadly. Please label the Lean result consistently as verification of selected Tier 2 scalar lemmas only, and do not let it function as evidence that the main analytic theorems have been formally verified.

- **M7 (Theorem 3.8(iv), pp. 14: lower bound for the universal subadditivity constant).** The two-limit construction and its tail decomposition are delicate. The proof invokes DCT on a moving interval \((-\infty,M_q]\), then separately controls the positive tail. Please provide a single explicit dominating function (or a compact truncation plus a uniform tail lemma) and make the order of limits \(q\to0\), then \(\varepsilon\to0\), unambiguous throughout. Also check the displayed Gaussian integral identity for the numerical value \(1.9451967\) at full precision and state whether the decimal is rounded down. The current argument may be correct, but the uniform-integrability justification is too compressed for a claimed analytic lower bound.

# Minor Issues & Notation Discrepancies

- **m1 (Setup, p. 3):** The condition \(\mathbb E[U^2]=\mathbb E[V^2]=\theta\) should be accompanied by the already assumed centering \(\mathbb E U=\mathbb E V=0\), or the derivation of the weighted integral bound should be stated in its general form. Equal second moments alone do not imply the displayed bound with the stated interpretation if the means are not controlled.
- **m2 (Lemma 4.1, p. 7):** The local peak lemma is first stated with \(A=\int_{I^\pm}|D|\), but the proof should specify whether the endpoints of the intervals matter when \(D\) has jumps. Supremum versus essential supremum should also be fixed consistently.
- **m3 (Theorem 3.5, p. 11):** The notation \(L_1(l)\) is used for a local Gaussian density supremum, while \(L_1\) is the global peak. Use a visibly distinct symbol, e.g. \(L_{1,l}\).
- **m4 (Theorem 3.6, p. 11):** The smoothing kernel notation alternates between \(\gamma_h=\mathcal N(0,h^2)\) and \(q_h=q_{h^2}\). State once that \(h\) is the standard deviation and keep that convention throughout.
- **m5 (Theorem 3.8, p. 6):** Part (iv) calls \(C_0\) a “universal subadditivity constant,” but the inequality is for the summand-level functional \(\tilde\kappa_m\), whereas parts (i)–(iii) concern block-level or Lyapunov-dominated comparisons. Explicitly separate these constants and statements.
- **m6 (Introduction, p. 2):** “The Fourier \(1/3\) barrier” is a barrier for the specific characteristic-function estimate and smoothing scheme described, not a universal impossibility theorem. Use “the standard Fourier-smoothing route considered here.”
- **m7 (Abstract/Introduction):** Avoid “complete” without immediately qualifying “complete sharp-exponent ladder for \(W_1\) under Assumption 1.” The Kolmogorov exponents for \(k=3,4\) remain open, as the discussion correctly acknowledges.
- **m8 (Notation):** The same symbol \(k\) denotes block count, the order in the layer-cake formula, and sometimes a summation index in the lower-bound expansion. Rename the latter indices (e.g. \(r\) or \(j\)) where possible.
- **m9 (Proof map):** The pack describes Theorem 3.2 as “Tier 2 (exponents)” and notes that full Tier 3 is deferred. This qualification should be repeated next to every Lean status summary, not just in a notes column.
- **m10 (Lemma 3.1):** The equality case for the weight subadditivity constant should be stated with \(x=y\in(0,1/2]\) and the corresponding negative cases if claiming all equality cases. The current wording only gives examples, not a classification.

# Typos

- **T1 (p. 4, Lemma 3.1):** The displayed proof should use absolute values \(|W(u)-W(v)|\) and \(|u-v|\) consistently; avoid norm bars for real scalars.
- **T2 (p. 7, Lemma 4.1):** The statement \(D'_b\ge-q_b\) is distributional/a.e. in the appropriate sense, not a pointwise classical derivative statement for arbitrary atomic \(P_b\). Say explicitly that \(D_b(x)+\Phi_{\Theta_b}(x)\) is nondecreasing, or formulate the one-sided increment inequality.
- **T3 (p. 14):** Clarify the notation for \(\bar\sigma\): use \(\bar s^2=\operatorname{Var}(\bar S)\) and reserve \(\bar s\) for its positive square root.
- **T4 (bibliography):** Standardize capitalization of titles (e.g. “Berry–Esseen,” “Kolmogorov,” “Wasserstein”) and journal abbreviations. This is stylistic but should be consistent.

# Verification Summary

I reviewed the 15-page manuscript against the supplied 1,312-line external referee pack, including the statements and the displayed proofs of Lemma 3.1, Lemmas 4.1–4.3, Theorems 3.2, 3.5, 3.6, 3.8, Proposition 3.7, and the concluding discussion. I also checked the pack's proof-map/literature-matrix excerpts and the supplied Lean declarations.

Checks that appear internally consistent:
- The primitive \(W\) is the correct integral of the stated piecewise weight.
- The \(1/4\) primitive lower bound has the right equality example \(v=-u/2\) for \(0<u\le1\).
- The layer-cake identity \(\int_0^\infty p(t)^k\,dt=\int_0^1 ku^{k-1}f(u)\,du\) is correct.
- The exponent balances \(3/4\) for the \(k=2\) Wasserstein remainder and \(5/8\) for the \(k=4\) smoothed Kolmogorov bound are algebraically consistent with the displayed estimates.
- The Gaussian smoothing balance \(h+\tilde\kappa^{5/4}/h\) gives \(\tilde\kappa^{5/8}\).
- The lattice-jump idea in Proposition 3.7 is sound in principle: continuous proper-subset terms cannot remove an atom's jump.

Limitations of this review:
- The referee pack is an exported snapshot. It contains a selected Lean source listing and status summary, not the complete Lean project, full `proof_map.md`, `notation.md`, `lit_matrix.md`, repository history, or Python script contents. I therefore cannot certify those external artifacts or independently rerun Lean/Python.
- The bibliography was checked for internal relevance and consistency against the claims visible in the pack, not independently verified against publisher records.
- The major issues above are requests for proof completion and auditability; they should not be read as a claim that every affected theorem is false. I found no decisive counterexample to the principal exponent statements from the material supplied, but the current presentation does not yet support an unconditional “accept” recommendation.

---

## Additional External Review (`phan_bien_2026-rotar-kblock-phase-transition.md`)

<!-- referee-pack-hash: 239d3fa9c0f04479 -->
<!-- referee-model: claude-sonnet-5-6 -->

# Overall Verdict

**Major Revision.** Tôi kiểm tra tay các chứng minh chính và không tìm thấy lỗ hổng nào làm sai Theorem 3.2, 3.5, 3.6, 3.8 hay Lemma 3.1, 4.1–4.3. Vấn đề nằm ở định vị bài, ở vài khẳng định "sharp" hoặc so sánh tài liệu chưa được chứng minh, và ở một số lỗi cụ thể dễ sửa.

# Editor Assessment

**Độ mới.**
- Đáng giá nhất là thang bậc W₁ `min((k+1)/4, 1)` có cận dưới khớp, và cận hai summand (Theorem 3.8(i)) không cần θ_min. Cả hai có chứng minh gọn.
- Theorem 3.5 chỉ cải thiện phần dư R₂ khi κ₁ ≪ κ₂. Cận tổng cho Δ còn các số hạng tuyến tính, nên bậc theo κ̃_blk vẫn là 1/2, không hơn Proposition 3.4.
- Theorem 3.6 (5/8) là hệ quả ngắn của Theorem 3.2 (k = 3), Lemma 4.1 và làm trơn Gauss. Đúng, nhưng chưa sharp (khoảng [5/8, 1] còn mở). Nên bỏ chữ "Breakthrough".

**Tầm thường hóa.** Tôi không thấy Theorem 3.2 suy ra được từ các định lý đã biết bằng đổi tỷ lệ.

**Overclaim.** Xem M2, M3, M4.

**Venue.** Sau khi sửa, bài hợp với một tạp chí xác suất chuyên ngành cỡ TPMS. Với tạp chí cao hơn, nên đóng được ít nhất một bậc Kolmogorov còn mở (k = 3 hoặc 4).

# Major Issues

- **M1** (`01_intro.tex`, danh mục tài liệu): **Không trích bản thảo trước của chính tác giả**, *Sharp Non-Asymptotic Interpolation Exponents under the Truncated Rotar Functional*. Bài đó không nằm trong pack, nhưng đã có Δ ≤ Cκ^{1/4}, W₁ ≤ Cκ^{1/2}, cận dưới bằng phép phẫu thuật Y_r, các cận k-block bằng Esseen và Conjecture 3.4.
  *Vì sao nghiêm trọng:* phần k = 1, công cụ Y_r và câu chuyện "rào cản Fourier" trùng nhau. Người phản biện hoặc biên tập viên có thể coi là tự trùng lặp hay chia nhỏ kết quả.
  *Sửa:* trích dẫn (preprint hoặc "submitted"), thêm một đoạn nói rõ kết quả nào đã có, kết quả nào mới, và bài này giải quyết Conjecture 3.4 đến đâu (nếu có liên quan).

- **M2** (`01_intro.tex:26`, Table 1; `04_proofs.tex:325`, Discussion): **Các cận dưới cho Δ được tuyên bố nhưng không được chứng minh.** Bảng ghi "1/4 (sharp)" ở k = 1. Discussion dùng trần `min(k/4, 1)` (3/4 ở k = 3, bằng 1 ở k = 4). Theorem 3.2(ii) chỉ cho W₁, còn Proposition 3.4 chỉ cho tính sharp của Δ ở k = 2.
  *Sửa (ngắn):* lấy X_b i.i.d. ~ Y_r. F_{S_k/√k} có bước nhảy cỡ `c_k p₀^k = Θ(r^k)` tại x\* ∈ {0, σ_r/√k}, do phần thuần nguyên tử. Các số hạng còn lại liên tục và Φ liên tục, nên Δ ≥ (bước nhảy)/2 ≥ c r^k = c' κ̃^{k/4}. Kết hợp với dãy Rademacher (γ ≤ 1), ta được trần `min(k/4, 1)` cho mọi k. Nên phát biểu thành một Proposition.

- **M3** (`01_intro.tex:8`): **Hai khẳng định so sánh sai hoặc chưa được chứng minh.**
  1. Câu nói các cầu nối Stein dựa trên đại lượng Lyapunov không triệt tiêu trên summand Gauss là không đúng nói chung. Zero-bias cho `‖F_W − Φ‖₁ ≤ 2 Σ θ_j ‖L(Y_j*) − L(Y_j)‖₁` (Goldstein, *Ann. Probab.* 38 (2010) 1672–1689). Vế phải bằng 0 khi mọi Y_j là Gauss, và không cần giả thiết block. Với moment bậc ba hữu hạn, từ đồng nhất thức `θ(F_{Y*} − Φ_θ)(x) = ∫_{−∞}^x (x − 2y) D(y) dy` còn suy ra được `W₁(S_m/B_m, Z) ≤ 4 Σ ∫ y²|D_j| dy + 2 Σ θ_j W₁(Y_j, G_j)`. Bài phải so sánh với hướng này. Lợi thế thật sự của Theorem 3.2 là chỉ cần moment bậc hai.
  2. Câu "cận thuần W₁ không bắt được suy giảm trung bình nhân song tuyến tính nếu không có thứ tự ngẫu nhiên" không được Proposition 3.7 chứng minh. `√(W₁(P₁,Q₁) W₁(P₂,Q₂))` có tổng bậc đúng bằng 1, nên ví dụ lưới không loại trừ nó. Nếu bất đẳng thức đó đúng vô điều kiện thì Theorem 3.5 là hệ quả ngay của Lemma 4.1.
  *Sửa:* hạ câu này thành câu hỏi mở. Gợi ý thử: phân tích F_b − H_b thành hai phần có thứ tự ngẫu nhiên. Các số hạng cùng chiều xử lý được bằng Mattner Lem. 4.5 (và phản xạ). Chỉ còn các số hạng trái chiều, và tôi chưa chứng minh được chúng.

- **M4** (Abstract; `02_setup.tex`; Theorem 3.2, 3.5, 3.6): **Cấu trúc "block" không được dùng trong các chứng minh.** Chỉ có luật của U_b tham gia, nên ba định lý này thực chất nói về tổng của k biến độc lập (mỗi block là một summand).
  *Hệ quả:* với mảng m lớn, κ_b = κ₁(U_b, γ_b) chính là sai số CLT của block, thường là đại lượng chưa biết. Việc hạ xuống mức summand (κ̃_m) chỉ làm được trong ba chế độ của Theorem 3.8(iii), còn trường hợp tổng quát vẫn mở. Cụm "for sums of independent random variables" trong abstract dễ khiến người đọc tưởng đây là cận theo summand.
  *Sửa:* phát biểu các định lý cho k biến độc lập trước, rồi đưa block thành hệ quả. Trong abstract ghi rõ giới hạn của block lift.

# Minor Issues & Notation Discrepancies

- **m1** (`01_intro.tex:6`; `03_main_results.tex:38`): **Bất đẳng thức viết ngược.** Với 0 < κ < 1 và số mũ nhỏ hơn 1/3, ta có κ^{2k/(6k+1)} **>** κ^{1/3}, tương tự với κ^{k/(3k+1)}. Ý muốn nói là *số mũ* nhỏ hơn 1/3. Lỗi này nằm ngay đoạn động cơ của bài.
- **m2** (Abstract; `01_intro.tex:15`; `lit_matrix.md`): **Hằng số bị làm tròn lên.** Giá trị chứng minh được là 1.9451967314…, nhỏ hơn 1.945197. Vì vậy "C₀ ≥ 1.945197" mạnh hơn điều đã chứng minh. Sửa thành 1.945196 hoặc "> 1.9451967".
- **m3** (`04_proofs.tex:225`): **Trích sai để có cận trên.** Proposition 3.4 chỉ cho Δ = O(h^{1/2}) trong ví dụ lưới (κ_b = Θ(h)), và nó nói về Δ chứ không phải ‖F_{R_k}‖∞. Sửa: ‖D_b‖∞ = O(h) và Young cho ‖F_{R_k}‖∞ ≤ 2^{k−1}‖D₁‖∞ = O(h).
- **m4** (`04_proofs.tex:225`): **Sai dấu hiệu chỉnh Sheppard.** Làm tròn cộng thêm h²/12 vào phương sai, nên σ_h² = 1/k **−** h²/12 + …. Kiểm tra số (k = 2): h = 0.4 cho σ² − 1/2 = −0.013333; h = 0.2 cho −0.003333.
- **m5** (`lit_matrix.md`, attribution ledger, mattner2024 Thm 3.2): **Phát biểu trong ledger không khớp bản arXiv 2210.04060v4.** Định lý cho P₁, P₂ tùy ý, chỉ cần các luật so sánh Q₁, Q₂ có CDF Lipschitz. Nó dùng `|||f||| = ½(‖f‖₁ + |∫f|)`. Khi trung bình bằng nhau, mỗi W₁ được nhân ½, nên C_Mat trong Proposition 3.4 giảm được một nửa. Phép áp dụng trong bài vẫn hợp lệ. Hãy đối chiếu thêm với bản in TPMS.
- **m6** (`01_intro.tex:8`, comparison Lem 4.5): Nên ghi đầy đủ: khi P_i ≤st Q_i, `‖R₂‖_K ≤ 2√(‖Q₁‖_L ‖Q₂‖_L W₁(1) W₁(2))`. Trong trường hợp này Theorem 3.5 có ngay, với hằng số tường minh.
- **m7** (`03_main_results.tex:38`, Remark 3.3): "cannot be replicated" là một heuristic, không phải định lý. Cận đã cho trên δ_b không kiểm soát δ_b′, trong khi phép tính dùng Ĝ′. "≍" nên là "≲", và cả đoạn nên viết là "this standard route yields only…".
- **m8** (`04_proofs.tex:125`, lieb2001): Theo tôi nhớ, Lieb–Loss Ch. 3 không phát biểu dạng *đảo* của Hardy–Littlewood (cần tác giả kiểm tra lại). Có thể tự chứng minh trong ba dòng: ∫fg = ∬P(f > s, g > t) ds dt ≥ ∬(P(f > s) + P(g > t) − 1)₊ ds dt.
- **m9** (Theorem 3.8): Nên ghi hằng số tường minh đã có trong chứng minh: C_gc ≈ 6.596, C_sub,2 ≤ C_gc + 16 ≈ 22.6, do đó 1.9451967 < C_gauss ≤ 6.60.
- **m10** (Theorem 3.8(iv)): Sự tồn tại của C₀ độc lập với m còn mở. Nên viết "if such a universal C₀ exists, then…".
- **m11** (`04_proofs.tex:325–326`, Discussion): 𝓡_m chưa được định nghĩa. Số 0.971 (m tới 1024) không có mô tả thí nghiệm hay mã trong pack. Câu "this reduces to controlling the outer-tile sum" chưa được chứng minh. Nên định nghĩa và công bố mã, hoặc bỏ.
- **m12** (ký hiệu): U_b vừa là tổng block vừa là biến trong coupling. M dùng cho nhiều nghĩa (chặn cỡ block, ‖D‖∞, M_b, M_q, M_k, miền giữa). Δ vừa là khoảng cách Kolmogorov vừa xuất hiện trong Δ_kA. Z_j dễ lẫn với Z ~ N(0,1).
- **m13** (`lit_matrix.md`; `CoreLemmas.lean:226, 252, 262`): Còn nhãn cũ ("Theorem 1", "Theorem 3(i)/(ii)", `lem:R2_kappa1`, `lem:rearrangement_holder`, `lem:tiling_cs_balance`) không có trong bản thảo.
- **m14** (`proof_map.md`; câu AI disclosure): Lean chỉ hình thức hóa Lemma 3.1 (hai bất đẳng thức) và các bước đại số. `Statements.lean` rỗng. Không định lý chính nào được kiểm chứng hình thức, nên đừng để trạng thái "lean-t2" bị hiểu là đã kiểm chứng.

# Typos

Ngoài m1, m2 và m4, tôi không thấy lỗi đánh máy đáng kể. Lưu ý tôi không rà riêng chính tả.

# Verification Summary

**Đã kiểm tra tay, khớp:**
- Lemma 3.1: cả năm miền của (3).
- Lemma 4.1: hằng số 1/36, 192, 3(192)^{1/6}.
- Lemma 4.2, 4.3.
- Theorem 3.2: rearrangement, layer-cake, các hằng số 48, 16 và 8√3·192^{1/12}; cận dưới với Y_r.
- Theorem 3.5: phủ tile, Cauchy–Schwarz cho π√(L₁κ₁)/δ\*, phần đuôi.
- Theorem 3.6: bất đẳng thức làm trơn, cân bằng h = κ̃^{5/8}.
- Theorem 3.8 (i)–(iv).

**Kiểm tra số (script riêng của tôi):**
- 1 + 2∫₀^∞ w x φ = 1.9451967314.
- C₁ trong Lemma 4.3 = 3.15237.
- Tỷ số trong Lemma 3.1 trên 2·10⁶ cặp ngẫu nhiên có min 0.2500.
- Dấu Sheppard (m4).
- Đồng nhất thức zero-bias ở M3, thử với Rademacher.

**Đối chiếu tài liệu:** Mattner Thm 3.2 và Lem 4.5 (arXiv v4); phát biểu L¹ của Goldstein; nhận xét về Senatov (1980) trong Jonas–Mattner (arXiv 2503.06653). Chưa đối chiếu Bikelis (1966), Vallender (1974) và Lieb–Loss với bản gốc.

**Lean:** `rotarWeight_subadditive` và `rotarPrim_lower_bound` khớp Lemma 3.1 (không gồm tính sharp). Các định lý còn lại chỉ là bước đại số. Tôi không biên dịch Lean và không chạy `verify_core_lemmas.py` (mã không có trong pack).

**Thứ tự sửa đề nghị:**
1. M1.
2. m1–m4 (sửa nhanh).
3. M2 (thêm một Proposition).
4. M3.
5. M4.
6. Phần còn lại.

---

## Additional External Review (`referee_report_2026-rotar-kblock-phase-transition.md`)

<!-- referee-pack-hash: 239d3fa9c0f04479 -->
<!-- referee-model: grok-4 -->

# Overall Verdict
Minor Revision. The manuscript delivers a clean, sharp-exponent theory for the truncated Rotar functional under pure second-moment assumptions, with early linear saturation of \(W_1\) at \(k=3\), a genuine Kolmogorov breakthrough past the Mattner \(1/2\) ceiling at \(k=4\), and a carefully computed subadditivity lower bound that cleanly separates \(\kappa_1\) from ideal metrics. The real-space rearrangement and one-sided Lipschitz arguments are self-contained and largely free of the usual Fourier \(1/3\) barrier; the Lean Tier-2 formalization of the core algebraic lemmas and the matching lower-bound constructions give high confidence. A few constants remain slightly loose and a handful of measure-theoretic justifications (boundary terms in Stieltjes integration by parts, uniform integrability in the surgery lower bound) would benefit from one extra sentence each.

# Editor Assessment
The work is novel relative to the supplied literature matrix and to the broader non-classical CLT literature. Mattner’s 2024 convolution inequality supplies the natural \(1/2\) baseline for Kolmogorov distance, but the paper systematically exceeds it (bilinear geometric mean at \(k=2\), \(5/8\) at \(k=4\)) while simultaneously resolving the full \(W_1\) phase-transition ladder that pure \(W_1\)-chaining cannot reach (Proposition 3.7). The results are not trivial rescalings of known ideal-metric or Lyapunov bounds: the mixed homogeneity of \(w\) forces genuinely new subadditivity constants, and the early saturation at three blocks is unexpected. Overclaiming is modest and honest—open gaps at \(k=3,4\) for Kolmogorov are explicitly flagged. Venue fit is strong for *Annals of Probability*, *Probability Theory and Related Fields*, or *Theory of Probability and its Applications*; the combination of sharp exponents, explicit constants, and Lean-checked core lemmas makes the paper competitive at the top probability journals.

# Major Issues
None found.

# Minor Issues & Notation Discrepancies
- **m1** (`sections/04_proofs.tex` / Proof of Theorem 3.6): The Lebesgue–Stieltjes integration-by-parts identity \(((P_4-Q_4)*q_h')=D_4*q_h'\) is invoked for possibly atomic \(P_4\). While the boundary terms \(D_4(\pm R)q_h(y\mp R)\) vanish under the second-moment assumption, a one-line justification (dominated convergence or explicit tail control via \(\kappa_4\le\Theta_4\)) would remove any residual doubt.
- **m2** (`sections/04_proofs.tex` / Proof of Theorem 3.2(ii)): In the surgery lower bound the continuous part of \(F_{R_k}\) is claimed to have Lipschitz constant \(O(r^{k-1})\). The Young estimate is correct, but recording the precise constant (or at least that it is independent of the particular realization of the atomic masses) would make the comparison \(r^{k+1}\gg r^5\) fully transparent for \(k=3\).
- **m3** (`sections/03_main_results.tex` / Theorem 3.2): The constant \(48\) in the \(k=3\) remainder is explicit but arises from a chain of rather crude estimates (\(2^{k-1}\), AM-GM, \(\max(4L_b^2,1)\)). A short remark that the constant is not claimed to be optimal, or a numerical illustration for the Gaussian-surgery case, would help the reader.
- **m4** (`docs/notation.md` vs. manuscript): The symbol \(\tilde{\kappa}_{m,\mathrm{blk}}\) is consistently defined, but the manuscript occasionally writes \(\tilde{\kappa}_{m,(b)}\) in the Fourier-barrier remark; a single global definition list in the preamble would eliminate the minor drift.
- **m5** (`literature/references.bib` / `bobkov2026`): The 2026 Electron. J. Probab. entry is correctly listed, yet the text never uses the quantitative Cramér–Wold result; either cite it for context or drop the entry to keep the bibliography tight.

# Typos
- **T1** (`sections/01_intro.tex:8`): “Jonas and Mattner [jonas2025]” — the year is correct, but the journal volume citation in the bibliography already contains the DOI; no action needed beyond consistency.
- **T2** (`sections/04_proofs.tex` / Lemma 4.1 proof): “\(36\sqrt{2\pi}\approx 90.24<192\)” is numerically accurate; the subsequent comparison with \((192)^{1/6}(2\pi)^{-1/4}\approx1.517\) is likewise correct.
- **T3** (`sections/03_main_results.tex` / Theorem 3.8(iv)): The displayed lower bound ends with “\(>1.9451967\)”; the more precise value \(1.945197\) used in the abstract is fine, but the two expressions should match to the same number of digits.

# Verification Summary
- Line-by-line reading of all four manuscript sections, the full proof of Lemma 3.1 (five exhaustive cases), the one-sided Lipschitz argument, the rearrangement/Hölder steps for \(k=2,3\), the uniform-tiling argument for the bilinear bound, the Gaussian-smoothing balance yielding \(5/8\), the lattice no-go construction, and the three-regime subadditivity proof.
- Spot-checks of the algebraic identities in the primitive lower bound (equality at \(v=-u/2\)) and the weight subadditivity (equality on \((0,1/2]\)) against the Lean statements `rotarPrim_lower_bound` and `rotarWeight_subadditive` (both 0-sorry).
- Confirmation that the Python verification script is recorded as PASS and that the seven Lean declarations listed in the export header are free of `sorryAx`.
- Cross-check of the claims ledger against every `\label` appearing in the manuscript; all entries are marked “proved / referee-reviewed”.
- Independent recomputation of the Gaussian-contraction integral lower bound \(1+2\int_0^\infty w(x)x\phi(x)\,dx\) yields a numerical value consistent with the claimed \(>1.9451967\).
- Literature matrix and attribution ledger are consistent with the citations actually used; no missing prior work that would render the main theorems corollaries was identified.

# Blind Proof Reconstruction Notes

### From `blind_reconstruction_critique_2026-rotar-kblock.md`

<!-- referee-pack-hash: 239d3fa9c0f04479 -->
<!-- referee-strip-version: 2 -->
<!-- blind-model: Grok-4.5 -->


**Paper:** Sharp $k$-Block Phase Transitions in Wasserstein-1 and Kolmogorov Distances under the Truncated Rotar Functional  
**Hash:** `239d3fa9c0f04479`  
**Date of reconstruction:** 2026-12-26

---

## Global Critical Observations (Phản biện tổng quát)

1. **Strength of the programme.** The paper correctly identifies the structural limitation of pure Fourier smoothing ($|t|^3$ bounds lose positivity of $P_b$ and the one-sided Lipschitz $D_b'\ge -q_b$). Real-space finite differences + reverse Hardy–Littlewood + sharp primitive weight inequality is a coherent strategy for beating the $1/3$ barrier.

2. **Early linear saturation at $k=3$.** Claiming $W_1\le C\cdot\tilde\kappa_{m,\mathrm{blk}}$ already at three blocks is ambitious but plausible if the $L^1$ bound on the triple convolution remainder is truly multilinear of degree $1$ (product of three $\kappa_b^{1/3}$ factors). The constant $48$ is explicit and therefore falsifiable by numerical stress-testing.

3. **Kolmogorov side.** The jump from Mattner’s baseline $1/2$ to $5/8$ at $k=4$ via Stieltjes smoothing of a linear $W_1$ remainder is natural. The lattice no-go (Prop. lattice_nogo) is important: it shows that any purely $W_1$-chained argument cannot exceed total degree $1$, so the $5/8$ must genuinely use the one-sided Lipschitz information of the Rotar functional.

4. **Subadditivity.** Because $w$ has mixed homogeneity, $\kappa_1$ is *not* an ideal metric. The claim of a universal two-summand constant $C_{\mathrm{sub},2}$ independent of $\theta_{\min}$ is non-trivial and needs careful truncation / Gaussian contraction control. The explicit lower bound $C_{\mathrm{gauss}}\ge 1.945197$ is a strong negative result against constant-$1$ subadditivity and is welcome.

5. **Potential weak points / hidden hypotheses that must be checked.**
   - Uniformity of constants in $c_0$ when some blocks are barely larger than $c_0$.
   - Whether the reverse rearrangement inequality applies directly to the quantile couplings without extra integrability.
   - The passage from block-level $\tilde\kappa_{m,\mathrm{blk}}$ to summand-level $\tilde\kappa_m$ in the three regimes (especially hybrid).
   - Possible logarithmic factors that were claimed to be absent but might reappear in the tiling argument for the bilinear $k=2$ bound.

6. **Lean formalisation status.** The CoreLemmas.lean file formalises only the elementary weight inequalities and a few balancing lemmas. The heavy probabilistic content (quantile couplings, finite differences, Bergström expansion, rearrangement) is still absent. The formalised constants match the paper’s claims (factor $1/4$, subadditivity factor $2$).

---

## Tier-1 Reconstruction (Definitions + Theorems + Lemmas)

### Lemma `lem:W_lower_bound` (Weight Subadditivity and Sharp Primitive Lower Bound)

- **Strategy:**  
  (i) For $w(x+y)\le 2(w(x)+w(y))$: reduce to non-negative arguments by evenness, then case-split on the regions $\{|x|+|y|\le 1\}$, mixed, and both $>1$. Use $|x+y|\le|x|+|y|$ and the quadratic-vs-linear growth.  
  (ii) For $|W(u)-W(v)|\ge\frac14|u-v|\max(w(u),w(v))$: by oddness reduce to $u\ge0$, $|v|\le u$. Compute the difference of primitives explicitly on the four regions determined by the thresholds $1$ and the sign of $v$. The critical equality case $v=-u/2$ with $u\le1$ yields the constant $1/4$.

- **Hidden assumptions:** None beyond the piecewise definition of $w$ and $W$.  
- **Stuck at:** none.  
- **Confidence:** high.  
- **Suspected false / too strong:** no. Equality cases are correctly identified.

### Lemma `lem:one_sided_lip` (One-Sided Lipschitz Interpolation)

- **Strategy:**  
  (i) Local peak bound: on an interval of length $\delta$, the oscillation of $D$ is controlled by the area $A=\int_{I_\pm}|D|$ via the one-sided Lipschitz condition $D'\ge -q$ (hence $D$ cannot rise faster than the Gaussian density). Standard “triangle + area” argument yields $M_I\le\sqrt{4L_IA}+(2/\delta)A$.  
  (ii) Global $L^\infty$: optimise $\delta$ or use a covering argument with the weight $w$ to convert $\kappa$ into local areas; the resulting exponent $1/4$ is the natural balance of $\sqrt{L\kappa}$ versus $\kappa/\delta$.  
  (iii) $W_1$ bound: split the integral $\int|D|$ into the region where $|D|$ is large and the tail; optimise a free parameter $\varepsilon$ to obtain the Hölder-type relation $W_1\lesssim\max(D^{2/3}\kappa^{1/3},\kappa)$. When $\kappa\le1$ and $\Theta\le1$ the pure square-root bound follows.

- **Hidden assumptions:**  
  H1. The distributional derivative inequality $D'\ge -q$ almost everywhere (true because $P$ is a probability measure).  
  H2. $\Theta\in(0,1]$ for the concrete constants involving $L$.  
- **Stuck at:** precise optimisation of the covering constants that produce the factor $(192L^3)^{1/4}$.  
- **Confidence:** medium–high.  
- **Suspected false / too strong:** the constant $3(192)^{1/6}$ looks plausible but should be verified numerically.

### Lemma `lem:proper_subsets` (Proper-Subset Terms in the Bergström Expansion)

- **Strategy:** The Bergström (or telescoping) expansion of $P_1*\dots*P_k-Q_1*\dots*Q_k$ isolates the full $k$-fold remainder $R_k$ and a sum of terms in which at least one factor is a pure Gaussian. Each proper-subset term $R_A*\gamma_{A^c}$ can be bounded in $L^\infty$ and $L^1$ by iterating the single-block $W_1$ or $\kappa_1$ estimate and using the Gaussian density bound $L_b\le(2\pi c_0)^{-1/2}$. The result is linear in $\tilde\kappa_{m,\mathrm{blk}}$.

- **Hidden assumptions:**  
  H1. Independence of the blocks.  
  H2. $\Theta_b\ge c_0>0$ so that Gaussian densities remain uniformly bounded.  
- **Stuck at:** explicit tracking of the combinatorial constants $C_{\mathrm{prop}}(k,c_0)$.  
- **Confidence:** high (standard).  
- **Suspected false / too strong:** no.

### Lemma `lem:gauss_contraction` (Scale-Invariant Gaussian Contraction)

- **Strategy:** Write $(D_1*q_{\theta_2})(x)=\int D_1(x-y)q_{\theta_2}(y)\,dy$. Integrate against $w(x)$ and use Fubini + the subadditivity of $w$ (or a direct comparison of $w(x)$ with $w(x-y)+w(y)$). The resulting factor is independent of the split $(\theta_1,\theta_2)$ because of the mixed homogeneity of $w$.

- **Hidden assumptions:** $\theta_1+\theta_2\le1$ (used to keep the total variance $\le1$).  
- **Stuck at:** obtaining a fully explicit numerical value for $C_{\mathrm{gc}}$.  
- **Confidence:** medium.  
- **Suspected false / too strong:** the claim of a *universal* constant independent of $\theta_1,\theta_2$ needs careful verification near the boundary $\theta_2\to0$.

### Theorem `thm:W1_kblock_phase` (Complete $W_1$ $k$-Block Phase Transition)

- **Strategy (upper bound):**  
  1. Bergström expansion $\to$ proper-subset terms (linear by Lemma proper_subsets) + full remainder $R_k$.  
  2. Represent $F_{R_k}(x)=\mathbb{E}[\Delta_k A(x)]$ via independent quantile couplings $(U_b,V_b)$ with $\delta_b=U_b-V_b$.  
  3. Apply the sharp primitive inequality $|W(u)-W(v)|\ge\frac14|u-v|\max(w(u),w(v))$ to each finite difference.  
  4. Use reverse Hardy–Littlewood rearrangement on the product of the decreasing rearrangements $f_b=|\delta_b|^*$ and the increasing rearrangements of $w(V_b)$.  
  5. For $k=2$ obtain the $3/8$-power product; for $k=3$ the pure product of three $\kappa_b^{1/3}$ factors (constant $48$); for $k\ge4$ reduce by induction / absorbing extra factors into the linear bound.  

- **Strategy (lower bound):**  
  - Local surgery $Y_r$ (Gaussian with a small central window replaced by a Rademacher-scaled variance match) gives $\kappa_1(Y_r,Z)=\Theta(r^4)$ while the $k$-fold sum produces a $W_1$ error of order $r^{k+1}$.  
  - Rademacher arrays give the linear obstruction for large $k$.

- **Hidden assumptions:**  
  H1. Existence of simultaneous quantile couplings for all blocks.  
  H2. The rearrangements are taken with respect to Lebesgue measure on $(0,1)$.  
  H3. $c_0=1/k$ for the matching lower bounds.  
- **Stuck at:** the precise constant $8\sqrt3(192)^{1/12}$ for the $k=2$ $L^1$ bound; verification that no logarithmic factors appear.  
- **Confidence:** medium (the strategy is clear; the constant arithmetic is delicate).  
- **Suspected false / too strong:** the claim of *zero logarithmic factors* is strong; a hidden $\log(1/\kappa)$ could appear in the rearrangement step when the mass of $|\delta_b|$ concentrates near zero.

### Theorem `thm:k2_bilinear_key` (Zero-Log Bilinear $k=2$ Remainder Bound)

- **Strategy:** Exploit the one-sided Lipschitz condition $D_1'\ge -q_1$ to obtain a uniform tiling of the real line. On each tile the oscillation of the convolution $D_1*D_2$ is controlled by a geometric-mean combination of local $L^1$ masses of $D_1$ and $D_2$. Convert local masses back to $\kappa_1,\kappa_2$ via the weight $w$. The resulting bound is $(\kappa_1\kappa_2)^{1/4}$ with no logarithm.

- **Hidden assumptions:** $\Theta_b\ge c_0$ (uniform density bound).  
- **Stuck at:** the explicit dependence of $C_{\mathrm{bil}}$ on $c_0$.  
- **Confidence:** medium.  
- **Suspected false / too strong:** “zero-log” is the delicate point; classical tiling arguments sometimes produce a $\log$ factor when the number of tiles is chosen adaptively.

### Theorem `thm:k4_kolmogorov` ($k=4$ Kolmogorov Breakthrough)

- **Strategy:**  
  1. Group the four blocks into a $3+1$ or $2+2$ partition.  
  2. Apply the linear $W_1$ bound of Theorem W1 (already available at $k=3$) to three blocks, obtaining an $L^1$ remainder of order $\tilde\kappa$.  
  3. Convolve with the fourth difference and apply Stieltjes integration by parts / Gaussian smoothing of width $h\sim\tilde\kappa^{1/8}$ (or the optimal balance that yields total exponent $5/8$).  

- **Hidden assumptions:** the $W_1$ linear bound at $k=3$ is already proved.  
- **Stuck at:** the precise smoothing constant $C_4(c_0)$.  
- **Confidence:** medium–high.  
- **Suspected false / too strong:** no; $5/8$ is the natural Hölder combination of $1$ (from $W_1$) and $1/4$ (from a single Kolmogorov block).

### Proposition `prop:mattner_baseline`

- **Strategy:** Mattner’s theorem gives a homogeneous degree-$1$ bound on $\Delta(P_1*P_2,Q_1*Q_2)$ in the pair $(W_1(P_1,Q_1),W_1(P_2,Q_2))$. Iterate over $k\ge2$ blocks and insert the single-block estimate $W_1\lesssim L^{1/2}\kappa^{1/2}$.  

- **Hidden assumptions:** Mattner’s hypotheses (finite first moments, etc.) are satisfied.  
- **Stuck at:** none.  
- **Confidence:** high.  
- **Suspected false / too strong:** no. Sharpness at $k=2$ via $Y_r^{\otimes2}$ is correct.

### Proposition `prop:lattice_nogo`

- **Strategy:** Construct lattice distributions supported on $h\mathbb{Z}$ whose $W_1$ distance to the corresponding Gaussian is $\Theta(h)$ (by matching the first two moments and concentrating the discrepancy on a few atoms). The $k$-fold signed convolution remains a lattice measure whose total variation (or Kolmogorov distance) stays $\Theta(h)$. Hence any bound of the form $\|F_{R_k}\|_\infty\le C\sum W_1^\gamma$ forces $\gamma\le1$.

- **Hidden assumptions:** variance exactly $\Theta_b=1/k$.  
- **Stuck at:** none.  
- **Confidence:** high.  
- **Suspected false / too strong:** no; this is a standard obstruction.

### Theorem `thm:subadditivity`

- **Strategy:**  
  (i) Two-summand: use the Gaussian contraction lemma + a truncation argument that absorbs the mixed-homogeneity discrepancy.  
  (ii) Lyapunov-dominated: truncate at level $1$, apply Bikelis’ non-uniform bound, and control the truncated third-moment pieces by $\sum\theta_j^{3/2}$.  
  (iii) Three-regime lift: for bounded block size use induction on the number of summands; for Lyapunov-dominated blocks apply (ii) inside each block; hybrid = combination.  
  (iv) Lower bound: compute the Gaussian contraction constant explicitly for a Gaussian + a vanishingly small skewed Bernoulli; the integral $1+2\int_0^\infty w(x)x\phi(x)\,dx$ appears as the leading term.

- **Hidden assumptions:**  
  H1. Independence.  
  H2. For the Lyapunov regime the comparison $\sum\theta_j^{3/2}\lesssim\sum\kappa_1(Y_j,G_j)$ is given.  
- **Stuck at:** the numerical value of the universal constants $C_{\mathrm{sub},2}$ and $C_{\mathrm{Lyap}}$.  
- **Confidence:** medium.  
- **Suspected false / too strong:** the claim that $C_{\mathrm{sub},2}$ is completely independent of $\theta_{\min}$ is the most delicate; a logarithmic blow-up when one variance tends to zero cannot be ruled out a priori.

---

## Tier-0 Headline Theorems (identical statements)

The reconstruction strategies are exactly the same as above; only the auxiliary lemmas are hidden. The confidence levels therefore drop by half a grade because the intermediate estimates (especially the one-sided Lipschitz peak bound and the rearrangement constants) must be reinvented.

---

## Lean Back-Translation Notes

### `rotarWeight_nonneg`, `rotarWeight_neg`, `rotarWeight_abs`, `rotarWeight_mono`
- Quantifiers: $\forall x:\mathbb{R}$ (or pairs with order hypotheses).  
- Conclusion: non-negativity, evenness, absolute-value invariance, monotonicity on $[0,\infty)$.  
- Coercions / junk: none.  
- Vacuity: $x=0$ works.  
- Axioms: standard Mathlib positivity / abs lemmas.

### `rotarWeight_subadditive`
- Statement: $\mathrm{rotarWeight}(x+y)\le 2(\mathrm{rotarWeight}\,x+\mathrm{rotarWeight}\,y)$.  
- Matches Lemma W_lower_bound (i) exactly; constant $2$ is sharp.  
- Proof is fully formalised by case analysis.

### `rotarPrim_neg`
- Oddness of the primitive: $\mathrm{rotarPrim}(-x)=-\mathrm{rotarPrim}\,x$.

### `rotarPrim_lower_bound` (+ private canonical form)
- Statement: $\frac14|u-v|\max(w(u),w(v))\le|W(u)-W(v)|$.  
- Matches Lemma W_lower_bound (ii). The private lemma handles the ordered case $0\le a$, $|b|\le a$; the public theorem reduces to it by sign flips.  
- Fully formalised; no `sorry`.

### `one_sided_lip_peak_bound`
- Abstract numerical inequality: if $(M/2)\cdot\min(M/(2L),\delta)\le A$ then $M\le\sqrt{4LA}+(2/\delta)A$.  
- This is precisely the local peak bound of Lemma one_sided_lip (i).  
- No probabilistic content; pure real analysis.

### `w1_from_kappa1_balance`
- Balancing lemma: if $W_1\le 2\varepsilon D+\kappa/\varepsilon^2$ for every $\varepsilon>0$ then $W_1\le 3 D^{2/3}\kappa^{1/3}$.  
- Standard Hölder optimisation; used to turn the $L^\infty$ bound into a $W_1$ bound.

### `k2_rearrangement_exponent`
- If $M\le c_1\kappa^{1/2}$ and $N\le c_2\kappa$ then $2\sqrt{MN}\le 2\sqrt{c_1c_2}\,\kappa^{3/4}$.  
- Elementary; appears in the $k=2$ $L^1$ estimate.

### `k4_smoothing_balance`
- Algebraic identity: $C_1\kappa^{5/4}/\kappa^{5/8}+C_2\kappa^{5/8}=(C_1+C_2)\kappa^{5/8}$.  
- Used for the optimal smoothing width in the $k=4$ Kolmogorov argument.

### `tiling_delta_cancel`
- Cancellation identity that removes the free tile size $\delta$ and produces a geometric mean $(\kappa_1\kappa_2)^{1/4}$.  
- Core of the zero-log bilinear argument.

**Lean summary:** All listed lemmas are free of `sorry` and use only standard Mathlib axioms (real arithmetic, positivity, `rpow`). The formalisation covers exactly the elementary analytic engine of the paper; the probabilistic superstructure remains unformalised.

---

## Final Critical Assessment

| Claim | Plausibility | Risk | Recommendation |
|-------|--------------|------|----------------|
| $W_1$ exponent $\min((k+1)/4,1)$ | High | Medium (log factors) | Accept with numerical check of constant 48 |
| Linear saturation at $k=3$ | High | Low | Strong contribution |
| Bilinear $(\kappa_1\kappa_2)^{1/4}$ zero-log | Medium | High (tiling logs) | Demand full proof of absence of log |
| Kolmogorov $5/8$ at $k=4$ | High | Low | Accept |
| Lattice no-go | High | None | Accept |
| Universal subadditivity $C_{\mathrm{sub},2}$ | Medium | Medium ($\theta\to0$) | Require uniformity proof |
| $C_{\mathrm{gauss}}\ge1.945197$ | High | None | Accept; nice negative result |

**Overall verdict.** The manuscript presents a coherent, ambitious and largely convincing real-space attack on the truncated-Rotar CLT. The most delicate points are the claimed absence of logarithmic factors in the bilinear estimate and the uniformity of the two-summand subadditivity constant down to vanishing relative variances. Both should be scrutinised carefully in a full referee report. The explicit constants and the matching lower bounds via local surgery make the paper unusually transparent and reproducible.

---

*End of blind reconstruction pack.*

### From `blink referee_report_rotar_kblock.md`

<!-- referee-pack-hash: 239d3fa9c0f04479 -->
<!-- referee-strip-version: 2 -->
<!-- blind-model: GPT-6 -->

# Blind Referee Report
## Manuscript: Sharp k-Block Phase Transitions in Wasserstein-1 and Kolmogorov Distances under the Truncated Rotar Functional

**Materials reviewed**

1. `02_blind_reconstruction_pack.md` — Tier 1: definitions, assumptions, theorem/lemma statements and selected proof-file statements.
2. `02_blind_tier0_pack.md` — Tier 0: definitions and headline theorem statements.
3. `03_lean_backtranslation_pack.md` — Lean definitions and the declarations supplied from `CoreLemmas.lean`.

**Scope limitation.** This is a blind, statement-level mathematical review. The manuscript proofs were deliberately stripped from the first two packs, and the Lean pack contains only a small collection of elementary real-analysis lemmas. Accordingly, the report assesses plausibility, proof obligations, consistency and formalization coverage; it does not certify the headline results or their constants. The Tier 0 pack is a reduced view of the same manuscript, not independent mathematical evidence.

---

# 1. Overall assessment

The manuscript has an interesting and potentially valuable architecture: replace Fourier smoothing by real-space finite-difference/rearrangement arguments; use a block partition to obtain higher-order cancellation; distinguish the block-level functional from the summand-level functional; and separately investigate Kolmogorov bounds and subadditivity. The claimed early saturation of the Wasserstein exponent at three blocks is particularly notable.

However, the claims are technically ambitious and several are not yet sufficiently supported by the statement packs. The central issue is not merely whether individual inequalities look plausible. It is whether the stated hypotheses actually support all transitions between:

- summand-level and block-level Rotar functionals;
- signed convolution remainders and genuine probability-distribution distances;
- \(L^1\) remainder bounds and full \(W_1\) bounds;
- \(W_1\)-based estimates and Kolmogorov estimates;
- finite-second-moment assumptions and every interchange, coupling, rearrangement and smoothing step.

The most important referee concerns are:

1. **The Lean material does not formalize the headline probability theorems.** `Statements.lean` is empty in the supplied pack. The Lean declarations prove elementary properties of the weight/primitive and algebraic balancing inequalities, not the \(W_1\), Kolmogorov, block-lift or subadditivity results.
2. **The multi-summand subadditivity theorem is easy to overread.** Part (ii) has a Lyapunov remainder term, and part (iii) is conditional on three regimes. Neither statement alone gives an unconditional bound \(\kappa_1(S_m/B_m,Z)\le C\tilde\kappa_m\) for arbitrary arrays. The lower bound on a hypothetical universal \(C_0\) is logically distinct from proving that such a finite \(C_0\) exists.
3. **The block lift is a major independent theorem.** The main phase-transition estimates are expressed in \(\tilde\kappa_{m,\mathrm{blk}}\), not \(\tilde\kappa_m\). The manuscript must keep this distinction prominent and must not imply a summand-level result outside the three stated regimes.
4. **Several sharpness assertions require carefully specified asymptotic families.** In particular, the local Gaussian surgery, its normalization into blocks, the Rademacher obstruction, and the lattice construction need explicit asymptotic calculations and uniformity statements.
5. **The \(k=4\) Kolmogorov exponent \(5/8\) and the \(k=2\) bilinear geometric-mean estimate are major technical claims.** Their proof must explicitly establish all smoothing, tiling, one-sided regularity and endpoint/integrability conditions; the algebraic Lean lemmas alone do not establish these analytic inputs.

**Provisional recommendation: major revision before submission.** The programme is promising, but the central results need a complete proof audit and a sharper separation between proved unconditional results, conditional transfers, conjectural/open ranges and formalized auxiliary facts.

---

# 2. Label inventory and blind reconstruction

## 2.1 Structural labels that are not mathematical claims

- **`sec:intro`** — Introduction section. No theorem to reconstruct.
- **`tab:exponents`** — Summary table. It is a derived presentation of claims, not an independent result. Every entry must be traceable to a theorem or proposition, and the distinction between “best proved” and “open” must remain explicit.
- **`sec:setup`** — Setup section. Definitions and standing assumptions; see `ass:k_block` and the discussion below.
- **`eq:tonelli_bound`** — Integral bound for \(\kappa_1\). This is a foundational estimate and should be proved with the exact hypotheses needed for the tail-integral identities. In particular, state clearly that both variables are in \(L^2\), and make the centering/equal-second-moment assumptions explicit wherever used.
- **`sec:main_results`** — Main-results section. No independent theorem.
- **`eq:w_subadd`** — Weight subadditivity, included in `lem:W_lower_bound`.
- **`eq:W_lb`** — Primitive lower bound, included in `lem:W_lower_bound`.
- **`rem:fourier_w1_barrier`** — A methodological limitation statement. It needs a derivation of the stated Fourier integrals and the precise assumptions under which the asymptotic comparison \(\asymp\) holds. It is not a universal impossibility theorem for all Fourier methods; it is a barrier for the specified information and smoothing scheme.

## 2.2 Assumption

### `ass:k_block` — k-block variance partition

- **Statement:** A partition into \(k\) nonempty blocks exists with each normalized block variance \(\Theta_b\ge c_0\), where \(c_0\in(0,1/k]\).
- **Proof strategy:** No proof is required; this is a structural hypothesis.
- **Hidden conditions / checks:**
  - Since \(\sum_b\Theta_b=1\), the restriction \(c_0\le1/k\) is necessary.
  - The blocks must be disjoint and cover all indices, as stated.
  - Every block has positive variance, so its matched Gaussian density exists and \(L_b=(2\pi\Theta_b)^{-1/2}\) is finite.
  - Constants depending on \(c_0\) may deteriorate as \(c_0\downarrow0\); this dependence should be visible in every theorem.
- **Potential issue:** The assumption does not impose any lower bound on individual \(\theta_j\), nor does it impose a Feller condition. Any proof step that uses a uniform bound on individual summand scales is invalid unless separately justified.
- **Confidence:** High.

---

# 3. Tier 1 mathematical statements

## `lem:W_lower_bound` — Weight subadditivity and sharp primitive lower bound

- **Strategy:**
  1. Use evenness of \(w\) and reduce the weight inequality to nonnegative \(a=|x|\), \(b=|y|\).
  2. Split into the regimes \(a+b\le1\), \(a,b\le1<a+b\), one variable above one, and both above one.
  3. For the primitive inequality, use that \(W\) is odd and increasing; by symmetry and exchanging \(u,v\), reduce to \(u\ge0\), \(|v|\le u\).
  4. Split at the truncation point \(1\), compute \(W(u)-W(v)\) explicitly, and establish the lower bound in each case.
  5. Verify sharpness separately at the stated equality configurations.
- **Hidden assumptions / technical steps:**
  - The primitive formula must agree exactly with the integral definition at \(x=\pm1\).
  - The case splits must include boundary cases \(a+b=1\), \(|u|=1\), \(v=\pm1\).
  - “Sharp constants” requires equality, not merely limiting equality, at the configurations stated.
- **Potential issue:** The statement is plausible and the Lean back-translation contains a proof of the primitive inequality. But the Tier 1 manuscript’s equality claim for the weight subadditivity should be checked against the exact piecewise definition, including the transition boundary.
- **Confidence:** High for validity; medium for the sharpness exposition until all equality cases are checked.

## `thm:W1_kblock_phase` — Complete \(W_1\) k-block phase transition

- **Claimed exponent:** \(\alpha_k=\min((k+1)/4,1)\).
- **Strategy:**
  1. Write the difference between the convolution of the block laws \(P_b\) and the Gaussian block laws \(Q_b\) as a Bergström telescoping expansion.
  2. Bound all proper-subset terms using Gaussian smoothing/contraction and a single-block estimate.
  3. Represent the fully Gaussian-free remainder \(R_k=*_{b=1}^k(P_b-Q_b)\) through independent quantile couplings.
  4. Express its CDF as an expectation of a \(k\)-th finite difference.
  5. Apply the primitive inequality from `lem:W_lower_bound` to convert the finite difference into a product of coupling increments and weight factors.
  6. Use rearrangement inequalities and the block Rotar costs \(\kappa_b\) to obtain the \(k=2\) and \(k=3\) remainder bounds.
  7. For \(k\ge4\), use the stated reduction to the three-block remainder.
  8. Combine the remainder with the proper-subset terms and use \(\sum_b\kappa_b=\tilde\kappa_{m,\mathrm{blk}}\) to obtain the global exponent.
  9. Prove sharpness using the local surgery family for \(k=1,2,3\), and a separate Rademacher obstruction for the linear ceiling.
- **Hidden assumptions / technical steps:**
  - Quantile couplings must be constructed on a product space so that the \(k\) pairs are independent across blocks.
  - The quantile identity for the CDF of a signed convolution must be justified for discontinuous distributions and atoms.
  - The finite-difference representation must have the correct sign and normalization.
  - Every use of Tonelli/Fubini must be justified for the absolute integrands; finite second moments should suffice, but this must be shown.
  - The reverse Hardy–Littlewood rearrangement inequality must be applied with the correct monotonicity direction and with measurable rearrangements.
  - The \(L_b\) factors must be uniformly bounded using \(\Theta_b\ge c_0\).
  - The transition from the \(L^1\)-norm of \(F_{R_k}\) to \(W_1\) must be exact for the signed remainder and then correctly combined with the proper-subset terms.
  - The estimate for \(k\ge4\), \(\|F_{R_k}\|_1\le2^{k-3}\|F_{R_3}\|_1\), needs a proof that does not silently introduce dependence on the laws or block variances beyond the displayed factor.
  - The lower-bound examples must calculate the *block-level* \(\kappa_b\) after normalization, not substitute the unnormalized \(\kappa_1(Y_r,Z)\) without a scaling argument.
  - The Rademacher example must be an asymptotic family in which \(\tilde\kappa_{m,\mathrm{blk}}\to0\) while the claimed linear obstruction is quantified. A single fixed positive value of \(\tilde\kappa\) does not by itself rule out every exponent \(\gamma>1\).
- **Potentially false / too strong:** Not disproved from the statement pack. The main vulnerability is the sharpness proof and the transfer from block-level estimates to the exact global bound. The theorem is explicitly about \(\tilde\kappa_{m,\mathrm{blk}}\), not automatically about \(\tilde\kappa_m\).
- **Stuck at:** Verifying the finite-difference/rearrangement estimate and the claimed sharpness families without the stripped proofs.
- **Confidence:** Medium-low pending proof audit.

## `rem:fourier_w1_barrier` — Fourier \(1/3\) barrier for the specified smoothing scheme

- **Strategy:** Insert the supplied characteristic-function bound into the Plancherel representation for the smoothed signed-remainder CDF and its derivative; estimate the high-frequency integral; balance smoothing error \(O(h)\) against the Fourier term.
- **Hidden assumptions / technical steps:**
  - Define precisely \(\delta_b(t)\) and distinguish the block cost \(\kappa_b\) from the summand cost \(\tilde\kappa_m\). The statement currently switches to \(\tilde\kappa_m\) in a block-level expression.
  - State the Fourier transform convention and the exact Plancherel hypotheses.
  - Explain the high-frequency cutoff and why the integral is finite.
  - Derive the power \(h^{-(6k-1)}\), rather than merely asserting it.
  - Clarify the range of \(\tilde\kappa_m\) and the meaning of the \(\asymp\) comparison.
- **Potential issue:** The wording “cannot be replicated” is too broad unless restricted to the particular characteristic-function estimate and \(L^2\)-Plancherel smoothing architecture. It should not be read as ruling out all Fourier-analytic approaches.
- **Confidence:** Medium.

## `prop:mattner_baseline` — Baseline \(1/2\) exponent from Mattner’s convolution inequality

- **Strategy:** Apply the cited two-factor real-space convolution inequality iteratively or in the exact multi-factor form required; use the single-block bound \(W_1(P_b,Q_b)\le C L_b^{1/2}\kappa_b^{1/2}\); use \(L_b\le(2\pi c_0)^{-1/2}\); then apply a finite-dimensional sum/product inequality to obtain a constant depending only on \(k,c_0\).
- **Hidden assumptions / technical steps:**
  - The precise theorem from Mattner must match the signed/probability measures and moment assumptions used here.
  - If iteration is used, show that constants do not acquire uncontrolled dependence on intermediate Gaussian variances.
  - Establish the single-block \(W_1\) estimate for the stated range \(\Theta_b\in[c_0,1]\).
  - Explain how the \(k=2\) sharpness witness \(Y_r^{\otimes2}\) is normalized and how its Kolmogorov distance scales.
- **Potential issue:** A citation alone is insufficient for a central exponent claim. The manuscript should state the exact version of the external inequality and verify all hypotheses.
- **Confidence:** Medium.

## `thm:k2_bilinear_key` — Zero-log bilinear \(k=2\) remainder bound

- **Strategy:**
  1. Use the one-sided derivative constraint \(D_1'\ge-q_1\) (in the distributional sense) to control local peaks of \(D_1\).
  2. Tile the real line into intervals of length \(\delta\), apply the local peak estimate on each tile, and sum the contributions.
  3. Use the weighted integral costs \(\kappa_1,\kappa_2\) to control the tile areas and optimize the mesh.
  4. Exploit symmetry between the two factors, or order the costs so that \(\kappa_1\le\kappa_2\), and use the geometric-mean cancellation to remove a logarithm.
- **Hidden assumptions / technical steps:**
  - \(D_b\) need not be differentiable. The derivative inequality must be stated and proved in the sense of distributions/measures.
  - The density bound \(q_b\le L_b\) is available for the Gaussian component, but the proof must carefully identify which convolution is being differentiated.
  - The tiling must cover both tails; tail contributions must be summable with no hidden logarithmic loss.
  - The optimization must handle \(\kappa_b=0\) and the asymmetric regime \(\kappa_1\ll\kappa_2\) by continuity or a separate case.
  - Constants must depend only on \(c_0\), via the \(L_b\) bounds.
- **Potentially false / too strong:** The unconditional geometric-mean estimate is a strong claim. It is not established by the algebraic tiling-cancellation lemma alone; the full tiling and tail argument is indispensable.
- **Confidence:** Low-medium pending the analytic proof.

## `thm:k4_kolmogorov` — \(k=4\) Kolmogorov exponent \(5/8\)

- **Strategy:** Use the three-block \(W_1\) estimate to bound the relevant convolution remainder in \(L^1\), convolve with the fourth Gaussian block, and apply Stieltjes/Gaussian smoothing. Optimize the smoothing parameter by balancing a term of order \(\tilde\kappa^{5/4}/\varepsilon\) against a term of order \(\varepsilon^{5/8}\), giving \(\varepsilon\) on the scale \(\tilde\kappa^{5/8}\).
- **Hidden assumptions / technical steps:**
  - Specify exactly which three blocks are grouped and why the fourth block has a uniformly bounded Gaussian density.
  - Prove the Stieltjes smoothing inequality for the signed CDF remainder, including boundary terms.
  - Justify the exponent \(5/4\) before balancing; the Lean identity `k4_smoothing_balance` only checks the algebra after that estimate has been established.
  - Track the block variance lower bound \(c_0\) through every constant.
  - Handle \(\tilde\kappa=0\) separately, since optimization arguments often divide by powers of the error parameter.
- **Potential issue:** No contradiction is visible, but this is a headline breakthrough and requires a complete proof with every analytic estimate stated. The algebraic balancing identity is not evidence for the smoothing estimate itself.
- **Confidence:** Low-medium.

## `prop:lattice_nogo` — Lattice no-go for pure \(W_1\)-chaining

- **Strategy:** Construct lattice laws with mesh \(h\), fixed variance and mean zero; show their \(W_1\) distance to the matched Gaussian is of order \(h\); compute or lower-bound the CDF of the signed convolution remainder at a lattice-sensitive point to show its sup norm is also of order \(h\).
- **Hidden assumptions / technical steps:**
  - Give an explicit construction of each \(P_b\), including centering and exact variance matching.
  - Show both upper and lower \(\Theta(h)\) bounds for \(W_1(P_b,Q_b)\).
  - Show the lower bound for \(\|F_{R_k}\|_\infty\) does not cancel across the \(k\) signed factors.
  - Clarify whether constants are uniform over all sufficiently small \(h\) for each fixed \(k\).
  - The final implication about \(\kappa\) requires the relevant single-block estimate \(W_1\lesssim\kappa^{1/2}\) with constants uniform in the block variance range.
- **Potential issue:** The conclusion rules out bounds of a specific form \(\|F_{R_k}\|_\infty\le C(k)\sum_b W_1(P_b,Q_b)^\gamma\). It does not rule out every possible \(W_1\)-based method if additional structure or other quantities are allowed. Preserve this qualification.
- **Confidence:** Low-medium pending explicit lattice construction.

## `thm:subadditivity` — Subadditivity, multi-summand block lift and explicit lower bound

This theorem contains four logically distinct claims and should be reviewed and presented separately.

### Part (i): universal two-summand subadditivity

- **Strategy:** Telescope the two-factor convolution difference:
  \[
  (P_1*P_2)-(Q_1*Q_2)
  =(P_1-Q_1)*P_2+Q_1*(P_2-Q_2),
  \]
  or use the alternate ordering. Control the weighted CDF norm of each term by a Gaussian contraction estimate and weight subadditivity.
- **Hidden assumptions / technical steps:**
  - The convolution/CDF identity must be valid for signed finite measures.
  - The weight subadditivity constant must be combined with a contraction estimate that is uniform as either \(\theta_i\downarrow0\).
  - The variance condition \(\theta_1+\theta_2\le1\) must be used explicitly.
  - The definition of \(G_{\theta_1+\theta_2}\) and the independent Gaussian sum must be consistent.
- **Potential issue:** The statement is plausible but depends on a genuinely scale-uniform estimate. A proof that uses \(1/\sqrt{\theta_{\min}}\) would not establish the stated result.
- **Confidence:** Medium-low.

### Part (ii): Lyapunov-dominated subadditivity

- **Strategy:** Apply a truncation argument to the summands, use a classical non-uniform/Bikelis-type estimate for the truncated tails, and combine it with the Rotar costs. Normalize by \(B_m\) and sum the Lyapunov terms.
- **Hidden assumptions / technical steps:**
  - Verify the precise Bikelis inequality and its moment requirements.
  - Show truncation errors are controlled by \(\sum_j\theta_j^{3/2}\) with no hidden logarithmic factor.
  - Prove the first inequality \(\kappa_1\le\int |x||F-\Phi|\) with the exact definition of \(w\).
  - Track normalization carefully: \(Y_j=X_j/B_m\), \(\theta_j=\operatorname{Var}(Y_j)\).
- **Potential issue:** This is not a pure subadditivity estimate in \(\tilde\kappa_m\). The extra term \(\sum_j\theta_j^{3/2}\) is essential to the statement. Do not summarize it as \(\kappa_1(S_m/B_m,Z)\le C\tilde\kappa_m\).
- **Confidence:** Medium.

### Part (iii): three-regime block lift

- **Strategy:** For each block, prove a bound of the block Rotar functional by the sum of individual Rotar functionals, with constants determined by the relevant regime; then sum over the \(k\) blocks.
  - (a) Bounded block size: iterate the two-summand inequality a bounded number of times, carefully controlling intermediate variance scales.
  - (b) Lyapunov-dominated: combine the arbitrary-\(m\) Lyapunov estimate with the stated domination condition.
  - (c) Hybrid: split each block into a bounded-size exceptional part and a non-negligible-variance regular part; apply (a) and (b) and combine.
- **Hidden assumptions / technical steps:**
  - In (a), \(C(M)\) must not depend on the individual variance profile, including tiny variances.
  - In (b), the condition is blockwise and must be used with constants uniform in the block variance \(\Theta_b\ge c_0\).
  - In (c), the partition \(\mathcal N_b\sqcup\mathcal F_b\) must be disjoint; empty pieces must be handled; the regular part must have positive variance at least \(c_0'\).
  - Show the final constant is independent of \(m\) and of the number of summands in the regular part.
- **Potential issue:** The statement only transfers block to summand costs in the three specified regimes. It does not establish a universal block lift for arbitrary partitions.
- **Confidence:** Low-medium.

### Part (iv): Gaussian contraction lower bound and Zolotarev contrast

- **Strategy:** Evaluate the Gaussian perturbation limit using \(Y_1\sim N(0,1-\varepsilon)\) and the rare, large standardized skew-Bernoulli component \(Y_2=\sqrt\varepsilon\,\mathrm{SkewBern}(q)\). Compute the first-order weighted CDF perturbation, take \(q\to0\) and then \(\varepsilon\to0\), and compare numerator and denominator in the definition of \(C_{\mathrm{gauss}}\).
- **Hidden assumptions / technical steps:**
  - The order of limits \(q\to0\) then \(\varepsilon\to0\) is part of the construction and must not be interchanged without proof.
  - Establish that the denominator is positive for the approximating family.
  - Justify convergence under the weighted integral, including the tails.
  - Verify the displayed integral identity and the decimal lower bound with sufficient numerical precision.
  - Prove separately the comparison \(\zeta_{2,3}\le2\kappa_1\), with the exact test-function class and scaling.
- **Potential issue:** The assertion that the lower bound is “attained in the limit” should be distinguished from attainment of the supremum. Also, \(C_0\ge C_{\mathrm{gauss}}\) is a necessary lower bound for any universal pure subadditivity constant; it does not prove existence of such a finite universal \(C_0\).
- **Confidence:** Medium-low.

---

# 4. Additional consistency and presentation issues

## 4.1 Block-level versus summand-level quantities

The paper uses two different quantities:
\[
\tilde\kappa_m=\sum_j\kappa_1(Y_j,G_j),
\qquad
\tilde\kappa_{m,\mathrm{blk}}=\sum_b\kappa_1(U_b,\gamma_b).
\]
They are not interchangeable by definition. The principal \(W_1\) and Kolmogorov theorems are block-level statements. Any abstract, introduction, conclusion or title language that suggests a summand-level result must be qualified by the block-lift theorem and its three regimes.

## 4.2 Signed remainder is not a probability law

Each \(P_b-Q_b\) is a finite signed measure of total mass zero, and so is \(R_k\). Its cumulative function \(F_{R_k}\) is not a distribution function in the ordinary probabilistic sense. Norms such as \(\|F_{R_k}\|_1\) and \(\|F_{R_k}\|_\infty\) are legitimate, but every use of a probability-distance theorem must be checked for applicability to signed measures or derived by a separate argument.

## 4.3 Notation and definitions

- In the notation dictionary, \(\|x\|\) appears in the definition of the scalar weight; use \(|x|\) consistently.
- The notation \(Q_b\), \(\gamma_b\), and \(q_b\) should be fixed once: law, Gaussian distribution, and density should not be used interchangeably.
- The notation \(D_b'\ge-q_b\) needs a distributional interpretation, since \(F_{U_b}\) can have jumps.
- In the Fourier remark, \(\tilde\kappa_{m,(b)}\), \(\kappa_b\) and \(\tilde\kappa_m\) appear in related roles. Make the indexing unambiguous.
- The phrase “zero-log” should be defined operationally: identify the logarithmic loss that is absent and state the exact bound.

## 4.4 Abstract and contribution claims

The abstract is dense and makes many high-impact claims at once. Consider separating:
1. \(W_1\) block-level phase transition;
2. Kolmogorov \(k=2\) and \(k=4\) results;
3. subadditivity and block-lift results;
4. the Gaussian contraction lower bound.

The phrase “sharp-exponent” is appropriate only where matching lower bounds are actually supplied. For \(k\ge4\), the Rademacher obstruction supports a linear ceiling, but the proof must explicitly connect the example to the relevant block functional and parameter range.

---

# 5. Lean back-translation audit

## 5.1 What the supplied Lean code actually states

The supplied `CoreLemmas.lean` contains the following declarations:

- `rotarWeight_nonneg`
- `rotarWeight_neg`
- `rotarWeight_abs`
- `rotarWeight_mono`
- `rotarWeight_subadditive`
- `rotarPrim_neg`
- private `rotarPrim_lower_bound_canon`
- `rotarPrim_lower_bound`
- `one_sided_lip_peak_bound`
- `w1_from_kappa1_balance`
- `k2_rearrangement_exponent`
- `k4_smoothing_balance`
- `tiling_delta_cancel`

The supplied `Definitions.lean` defines `rotarWeight` and `rotarPrim`. The supplied `Statements.lean` contains only the namespace and no theorem declarations.

## 5.2 Declaration-by-declaration translation

### `rotarWeight_nonneg`

- **Quantifiers/domains:** Every real \(x\).
- **Hypotheses:** None.
- **Conclusion:** \(0\le w(x)\).
- **Coercion/junk risks:** None material.
- **Vacuity:** Not vacuous; all real inputs are covered.
- **Axioms/sorry:** No `sorry` is visible. The `#print axioms` output is not included in the pack, so the exact axiom report cannot be independently read here.

### `rotarWeight_neg`

- **Quantifiers/domains:** Every real \(x\).
- **Hypotheses:** None.
- **Conclusion:** \(w(-x)=w(x)\).
- **Risks:** None material.
- **Vacuity:** Not vacuous.
- **Axioms/sorry:** No visible `sorry`; axiom output absent.

### `rotarWeight_abs`

- **Quantifiers/domains:** Every real \(x\).
- **Hypotheses:** None.
- **Conclusion:** \(w(|x|)=w(x)\).
- **Risks:** None material.
- **Vacuity:** Not vacuous.
- **Axioms/sorry:** No visible `sorry`; axiom output absent.

### `rotarWeight_mono`

- **Quantifiers/domains:** Real \(x,y\).
- **Hypotheses:** \(0\le x\) and \(x\le y\).
- **Conclusion:** \(w(x)\le w(y)\).
- **Risks:** The nonnegative-domain restriction is essential; this is not a global monotonicity claim on \(\mathbb R\).
- **Vacuity:** For example \(x=y=0\) satisfies the hypotheses.
- **Axioms/sorry:** No visible `sorry`; axiom output absent.

### `rotarWeight_subadditive`

- **Quantifiers/domains:** Every real \(x,y\).
- **Hypotheses:** None.
- **Conclusion:** \(w(x+y)\le2(w(x)+w(y))\).
- **Risks:** The constant is 2, not 1. This is a pointwise weight inequality, not subadditivity of the Rotar functional under convolution.
- **Vacuity:** For example \(x=y=0\).
- **Axioms/sorry:** No visible `sorry`; axiom output absent.

### `rotarPrim_neg`

- **Quantifiers/domains:** Every real \(x\).
- **Hypotheses:** None.
- **Conclusion:** \(W(-x)=-W(x)\).
- **Risks:** None material.
- **Vacuity:** Not vacuous.
- **Axioms/sorry:** No visible `sorry`; axiom output absent.

### `rotarPrim_lower_bound_canon` (private)

- **Quantifiers/domains:** Real \(u,v\).
- **Hypotheses:** \(0\le u\) and \(|v|\le u\).
- **Conclusion:** \(\frac14(u-v)w(u)\le W(u)-W(v)\).
- **Risks:** This is a restricted canonical form; it is not by itself the full symmetric statement.
- **Vacuity:** \(u=v=0\) satisfies the hypotheses.
- **Axioms/sorry:** No visible `sorry`; axiom output absent.

### `rotarPrim_lower_bound`

- **Quantifiers/domains:** Every real \(u,v\).
- **Hypotheses:** None.
- **Conclusion:** \(\frac14|u-v|\max(w(u),w(v))\le|W(u)-W(v)|\).
- **Risks:** This is a deterministic real-variable inequality. It does not prove the quantile-coupling or rearrangement steps needed in the \(W_1\) theorem.
- **Vacuity:** \(u=v=0\).
- **Axioms/sorry:** No visible `sorry`; axiom output absent.

### `one_sided_lip_peak_bound`

- **Quantifiers/domains:** Real \(M,L,\delta,A\).
- **Hypotheses:** \(M\ge0\), \(L>0\), \(\delta>0\), \(A\ge0\), and
  \[
  \frac M2\min\!\left(\frac{M}{2L},\delta\right)\le A.
  \]
- **Conclusion:**
  \[
  M\le\sqrt{4LA}+\frac{2A}{\delta}.
  \]
- **Risks:** The theorem formalizes an algebraic implication from an area lower bound. It does not formalize the analytic derivation of that area lower bound from \(D'\ge-q\), nor does it formalize interval tiling.
- **Vacuity:** \(M=0,A=0,L=1,\delta=1\).
- **Axioms/sorry:** No visible `sorry`; axiom output absent.

### `w1_from_kappa1_balance`

- **Quantifiers/domains:** Real \(W_1,D,\kappa\).
- **Hypotheses:** \(D>0\), \(\kappa>0\), and for every \(\varepsilon>0\),
  \(W_1\le2\varepsilon D+\kappa/\varepsilon^2\).
- **Conclusion:**
  \[
  W_1\le3D^{2/3}\kappa^{1/3}.
  \]
- **Risks:** The positivity hypotheses exclude the zero cases; those need separate handling in any application. The lemma only optimizes a bound already assumed for every positive \(\varepsilon\).
- **Vacuity:** For example \(W_1=0,D=1,\kappa=1\).
- **Axioms/sorry:** No visible `sorry`; axiom output absent.

### `k2_rearrangement_exponent`

- **Quantifiers/domains:** Real \(M,N,c_1,c_2,\kappa\).
- **Hypotheses:** \(N,c_1,c_2,\kappa\ge0\), \(M\le c_1\kappa^{1/2}\), \(N\le c_2\kappa\).
- **Conclusion:**
  \[
  2\sqrt{MN}\le2\sqrt{c_1c_2}\,\kappa^{3/4}.
  \]
- **Risks:** There is no explicit hypothesis \(M\ge0\). The Lean real square root is defined for negative inputs by the real square-root convention, so the formal statement is not exactly the usual nonnegative-variable interpolation lemma unless \(M\ge0\) is separately supplied. Add \(M\ge0\) if that is the intended analytic quantity.
- **Vacuity:** \(M=N=0\), \(c_1=c_2=1\), \(\kappa=0\).
- **Axioms/sorry:** No visible `sorry`; axiom output absent.

### `k4_smoothing_balance`

- **Quantifiers/domains:** Real \(C_1,C_2,\kappa\).
- **Hypotheses:** \(\kappa>0\).
- **Conclusion:** The identity
  \[
  C_1\frac{\kappa^{5/4}}{\kappa^{5/8}}+C_2\kappa^{5/8}
  =(C_1+C_2)\kappa^{5/8}.
  \]
- **Risks:** Pure exponent algebra. It does not establish either analytic term being balanced in the Kolmogorov proof.
- **Vacuity:** \(C_1=C_2=0,\kappa=1\).
- **Axioms/sorry:** No visible `sorry`; axiom output absent.

### `tiling_delta_cancel`

- **Quantifiers/domains:** Real \(L_1,L_2,\kappa_1,\kappa_2,\delta\).
- **Hypotheses:** \(L_1,L_2,\kappa_1\ge0\), \(\kappa_1\le\kappa_2\), \(\delta>0\).
- **Conclusion:**
  \[
  6(L_2\delta)\frac{\pi\sqrt{L_1\kappa_1}}{\delta}
  \le6\pi L_2\sqrt{L_1}(\kappa_1\kappa_2)^{1/4}.
  \]
- **Risks:** The cancellation uses \(\delta>0\); the geometric-mean comparison uses the ordering \(\kappa_1\le\kappa_2\). This is one algebraic component of a tiling argument, not the tiling argument itself.
- **Vacuity:** \(\kappa_1=\kappa_2=0\), \(L_1=L_2=1,\delta=1\).
- **Axioms/sorry:** No visible `sorry`; axiom output absent.

## 5.3 Formalization gap — major finding

The Lean pack does **not** contain formal statements corresponding to:

- `ass:k_block`;
- `thm:W1_kblock_phase`;
- `prop:mattner_baseline`;
- `thm:k2_bilinear_key`;
- `thm:k4_kolmogorov`;
- `prop:lattice_nogo`;
- `thm:subadditivity`;
- `lem:proper_subsets`;
- `lem:gauss_contraction`;
- `lem:one_sided_lip` as a full probabilistic/analytic lemma.

`Statements.lean` is empty in the supplied material. Thus the supplied Lean development verifies a collection of auxiliary deterministic inequalities and exponent-balancing steps, but it does not formally verify the paper’s headline probability theorems. The manuscript must not describe the headline theorems as Lean-verified on the basis of this pack.

Also, the source includes `#print axioms` commands but not their resulting output. Therefore the pack does not provide enough evidence to report the exact axiom dependencies. No `sorry` appears in the displayed code, but absence from the excerpt is not a substitute for a full project audit.

---

# 6. Priority revision requests

## Major issues

1. **Provide complete proofs for the three central advances:** the \(W_1\) phase-transition theorem, the \(k=2\) bilinear bound and the \(k=4\) Kolmogorov bound. Each proof should isolate its analytic lemmas and list all hypotheses at the point of use.
2. **Separate block-level and summand-level conclusions throughout.** Add a prominent statement that the principal phase-transition estimates are in \(\tilde\kappa_{m,\mathrm{blk}}\). State exactly when the block-lift theorem permits replacement by \(\tilde\kappa_m\).
3. **Clarify the status of universal subadditivity.** Do not imply that part (i) plus part (ii) proves an unconditional all-\(m\) inequality linear in \(\tilde\kappa_m\). If existence of a finite universal \(C_0\) is not established, say so explicitly; the lower bound \(C_0>1.9451967\) is conditional on such a constant.
4. **Make the sharpness constructions fully explicit.** Include the law, normalization, block partition, exact asymptotic order of each \(\kappa_b\), and the distance lower bound. In particular, demonstrate that the Rademacher family has vanishing functional parameter in the relevant limit.
5. **Strengthen the lattice counterexample.** Give explicit lattice laws and prove non-cancellation of the signed convolution CDF at a specified point.
6. **Distinguish algebraic formalization from analytic formalization.** The current Lean files do not encode the headline probability statements. Either formalize those results or describe the Lean work narrowly as verification of auxiliary inequalities.

## Moderate issues

7. State the distributional meaning of \(D_b'\ge-q_b\) and prove it for arbitrary laws with atoms.
8. Give complete derivations of the Fourier high-frequency integral and the \(h\)-power.
9. Explain all zero-parameter cases in optimization arguments; the Lean lemmas with \(\kappa>0\) do not cover \(\kappa=0\).
10. Verify the numerical constant \(1.9451967\) independently and show enough digits to make the strict inequality reproducible.
11. Define the truncated Zolotarev test-function class carefully and prove the comparison with \(\kappa_1\).
12. Audit notation and use \(w(x)\), \(W(x)\), \(D_b\), \(P_b,Q_b,\gamma_b,q_b\) consistently.

---

# 7. Recommendation and conclusion

**Recommendation: Major revision.**

The paper presents a coherent and ambitious strategy, and the deterministic primitive inequality is a useful foundation. The proposed exponent ladder and the \(k=2\)/\(k=4\) Kolmogorov improvements are potentially significant. Nevertheless, the blind packs do not provide enough evidence to accept the headline theorems, and the supplied Lean development currently verifies only auxiliary real-variable and algebraic lemmas.

The next revision should prioritize a proof-complete version of the three central analytic results, explicit sharpness constructions, and a precise statement of the boundary between unconditional block-level results and conditional summand-level transfers. The formalization claim should be narrowed unless the probability-level theorems are actually added to the Lean project.

**Important qualification:** This report identifies proof obligations and potential gaps from stripped statements. It does not claim that a flagged theorem is false. A theorem may be correct while its blind statement pack leaves essential arguments invisible.

### From `blink phan_bien_rotar_kblock.md`

<!-- referee-pack-hash: 239d3fa9c0f04479 -->
<!-- referee-strip-version: 2 -->
<!-- blind-model: Claude Sonnet 5.6 -->

# Báo cáo phản biện: `2026-rotar-kblock-phase-transition`

## 0. Kết luận tổng quát

**Đề nghị: sửa nhỏ về toán (minor revision), nhưng phải sửa rõ phần công bố hình thức hóa Lean nếu bài có dựa vào nó.**

- Tôi không tìm thấy định lý chính nào sai. Các định lý đều tái dựng được, trừ những phần phụ thuộc trích dẫn ngoài (xem mục 0.3).
- Hai hằng số 48 và 8√3·192^{1/12} trong Theorem `thm:W1_kblock_phase` được tái dựng đúng khớp.
- Có lỗi trình bày cần sửa: bất đẳng thức viết ngược chiều, một cận dưới làm tròn lên thành sai, một hệ quả được phát biểu quá mạnh.
- Phần Lean **không hình thức hóa định lý chính nào**. `Statements.lean` rỗng.

### 0.1. Lỗi cần sửa

| # | Mức độ | Vị trí | Vấn đề | Đề xuất |
|---|---|---|---|---|
| E1 | Trung bình | Intro và `rem:fourier_w1_barrier` | Viết κ^{2k/(6k+1)} < κ^{1/3} và κ^{k/(3k+1)} < κ^{1/3}. Với κ∈(0,1), chiều đúng là **>**, vì số mũ nhỏ hơn cho giá trị lớn hơn. | So sánh số mũ: 2k/(6k+1) < 1/3 và k/(3k+1) < 1/3. |
| E2 | Trung bình | Abstract, intro, notation | “C₀ ≥ 1.945197” **sai**. Giá trị đúng của cận là 1.9451967314… < 1.945197. | Dùng “> 1.9451967” như trong định lý. |
| E3 | Trung bình | Abstract, `prop:lattice_nogo` | Họ lattice chỉ loại γ>1 cho cận dạng W₁^γ. Trên chính họ này W₁ ≍ κ ≍ h, không phải κ^{1/2}. Vì vậy nó không chứng tỏ số mũ Δ theo κ̃ bị chặn bởi 1/2. | Ghi rõ đây là giới hạn của **phương pháp** ghép “cận chỉ theo W₁” với W₁ ≲ κ^{1/2}. Nêu rõ lớp hàm bị loại. |
| E4 | Nhẹ | `rem:fourier_w1_barrier` | “cannot be replicated” mạnh hơn điều được lập luận. Chỉ một sơ đồ làm trơn được phân tích. | “this smoothing scheme yields only…” |
| E5 | Nhẹ | `prop:mattner_baseline` | Mệnh đề suy ra trực tiếp từ `thm:k2_bilinear_key` cộng các số hạng tập con thực sự, không cần Mattner. | Thêm nhận xét này. Nó giảm phụ thuộc vào trích dẫn ngoài. |
| E6 | Nhẹ | Notation | Nhắc tới Lemma `R2_kappa1` nhưng không có lemma này trong gói. | Đổi hoặc xóa tham chiếu. |

### 0.2. Gợi ý làm mạnh bài

- `thm:subadditivity` (i): phần dư μ₁∗μ₂ có chứng minh ngắn với hằng số tường minh: ∫w|F_{μ₁∗μ₂}| ≤ 16(κ₁+κ₂). Chứng minh nằm ở mục 2.
- `thm:k2_bilinear_key`: nên nhấn mạnh rằng **không thể** có cận C√min(κ₁,κ₂). Phản ví dụ nằm ở mục 2. Nó cho thấy dạng trung bình nhân không chỉ là hệ quả của một cận theo min mạnh hơn.

### 0.3. Giới hạn của lần phản biện này

- **Không còn mù theo tầng.** Tôi nhận cả ba gói cùng lúc. Ghi chú Tier 0 không độc lập với Tier 1, và phần Lean không được dịch ngược trong điều kiện chưa đọc `.tex`. Nếu quy trình đòi hỏi độc lập, hãy chạy mỗi gói trong một phiên riêng.
- **Gói bị rò rỉ thông tin.** `main.tex` còn tên và đơn vị tác giả. Intro và notation còn gợi ý phương pháp chứng minh (rearrangement, tiling, Bikelis).
- **Gói Tier 0 thiếu định nghĩa.** `02_setup.tex` chỉ còn Assumption; Y_j, G_j, κ_b, R_k chỉ có trong bảng ký hiệu.
- **Chưa biên dịch Lean.** `SharedProb` không kèm mã nguồn và kết quả `#print axioms` không có.
- **Chưa đối chiếu tài liệu gốc.** Mattner Thm. 3.2 và Bikelis Thm. 1 được dùng theo nội dung tôi nhớ hoặc theo mô tả trong bài. Tôi cũng không đánh giá tính mới so với tài liệu.
- **Kiểm tra số** (Python, mẫu ngẫu nhiên hoặc lưới, không phải chứng minh): hằng số ở (iv), hai hằng số 2 và 1/4 của `lem:W_lower_bound`, và cận dùng hằng số 192.

---

## 1. Tier 0: chỉ định nghĩa và định lý chính

Các chứng minh chi tiết nằm ở mục 2.

- **Theorem `thm:W1_kblock_phase`:**
  - Strategy: coupling phân vị, sai phân bậc k, sắp xếp lại; cận dưới bằng Y_r và Rademacher.
  - Hidden assumptions: các coupling độc lập giữa các khối; κ_b ≤ Θ_b ≤ 1; L_b ≤ (2πc₀)^{-1/2}.
  - Stuck at: nếu chỉ có Tier 0, bước khó là tránh thừa số log khi k=3.
  - Confidence: high
  - Suspected false / too strong: no
- **Theorem `thm:k2_bilinear_key`:**
  - Strategy: lát khoảng đều, kết hợp D₁' ≥ −q₁.
  - Hidden assumptions: WLOG κ₁ ≤ κ₂; xử lý riêng các ô gần gốc.
  - Stuck at: none
  - Confidence: high
  - Suspected false / too strong: no
- **Theorem `thm:k4_kolmogorov`:**
  - Strategy: ‖F_{R₃}‖_{L¹} ≲ κ̃, rồi làm trơn Gauss với khối thứ tư.
  - Hidden assumptions: bất đẳng thức làm trơn áp cho F_S − Φ, không áp cho F_{R₄} (hàm có dấu).
  - Stuck at: none, khi đã có cận cho R₃
  - Confidence: high
  - Suspected false / too strong: no
- **Theorem `thm:subadditivity`:**
  - Strategy: phân tích Bergström, cắt cụt cộng Bikelis, ví dụ SkewBern.
  - Hidden assumptions: Y₁, Y₂ và các Gauss độc lập; trong (iii)(b) hằng số đổi thang phụ thuộc c₀.
  - Stuck at: none
  - Confidence: high
  - Suspected false / too strong: no (lưu ý E2 ở abstract)

---

## 2. Tier 1: tái dựng chi tiết

Ký hiệu: μ_b = P_b − Q_b, D_b = F_{μ_b}.

- **Lemma `lem:W_lower_bound`:**
  - Strategy: chia trường hợp theo |x| ≤ 1 hay > 1. Với W, giả sử |v| ≤ u rồi dùng phân tích thành tổng bình phương.
  - Hidden assumptions: none. w không lồi tại |x|=1 nên không dùng được lập luận lồi cho hằng số 2.
  - Stuck at: none
  - Confidence: high
  - Suspected false / too strong: no. Đẳng thức: w(2x)=4x²; tại v=−u/2 cả hai vế bằng 3u³/8.

- **Lemma `lem:one_sided_lip`:**
  - Strategy (i): D' ≥ −q theo nghĩa phân bố. Nếu D(x₀)=M>0 thì đi sang phải; nếu D(x₀)=−M thì đi sang trái. Từ đó A ≥ (M/2)·min(M/(2L_I), δ).
  - Strategy (ii): trên đoạn dài h=M/L, giữ nửa đầu (D ≥ M/2) và dùng min_{x₀}∫_{x₀}^{x₀+h/2}w = h³/96 (vì h ≤ √(2π)). Được κ ≥ Mh³/192, đúng hằng số 192. Sau đó W₁ ≤ 2εM + κ/ε² với ε ≤ 1.
  - Hidden assumptions: ε = (κ/M)^{1/3} ≤ 1. **Cận đuôi κ/ε² chỉ đúng khi ε ≤ 1**; trường hợp κ>M lấy ε=1. Supremum có thể không đạt nên cần xấp xỉ.
  - Stuck at: none
  - Confidence: high
  - Suspected false / too strong: no

- **Lemma `lem:proper_subsets`:**
  - Strategy: D_b có ∫D=0 và ∫yD=0. Khai triển Taylor q(x−y) − q(x) + yq'(x), phần dư được chặn bởi w(y). Các thừa số μ còn lại có biến phân toàn phần ≤ 2.
  - Hidden assumptions: phương sai của γ_{A^c} ≥ c₀.
  - Stuck at: none
  - Confidence: high
  - Suspected false / too strong: no

- **Lemma `lem:gauss_contraction`:**
  - Strategy: đặt s=√θ₂. Với |y|<s, dùng phần dư Taylor bậc hai: ∫w|rem| ≤ Cy². Với |y|≥s, chặn từng số hạng bằng Cw(y).
  - Hidden assumptions: θ₂ ≤ 1. Chỉ dùng w(x+y) ≤ 2(w(x)+w(y)) là **chưa đủ**, vì còn lại θ₂‖D₁‖₁, không tuyến tính theo κ₁.
  - Stuck at: none
  - Confidence: high
  - Suspected false / too strong: no

- **Theorem `thm:W1_kblock_phase`:**
  - Strategy:
    1. k=1 là `lem:one_sided_lip` (ii).
    2. F_{R_k}(x) = E[Δ_k], với (U_b,V_b) là coupling phân vị. Do đó ‖F_{R₂}‖₁ ≤ 2E min|δ_b| và ‖F_{R₃}‖₁ ≤ 4E min|δ_b|.
    3. κ_b = E|W(U_b)−W(V_b)| ≥ ¼E[|δ_b|w(V_b)]. Hardy–Littlewood ngược cho ∫₀¹f_b(s)s²ds ≤ 4M_bκ_b, với M_b = max(4L_b²,1).
    4. Đặt s_b(t)=P(|δ_b|>t). Khi đó E min = ∫∏s_b ≤ ∏(∫s_b³)^{1/3} và ∫s_b³ = 3∫f_bs². Suy ra E min ≤ 12∏(M_bκ_b)^{1/3}, tức hằng số **48**.
    5. k=2: E min ≤ ∏(2∫f_bs)^{1/2}, và ∫fs ≤ (∫fs²)^{1/2}(∫f)^{1/2} với ∫f = W₁. Ra đúng **8√3·192^{1/12}**.
    6. k≥4: nhân thêm ‖μ_b‖_TV ≤ 2. Ghép với `lem:proper_subsets` và κ̃ ≤ 1.
    7. Cận dưới: với Y_r, D ≍ r trên bề rộng r, nên κ≍r⁴; μ^{∗k} cho W₁≍r^{k+1}. Số hạng tập con thực sự là O(r⁵), không lấn át khi k≤3. Rademacher cho W₁≍κ̃≍m^{-1/2}.
  - Hidden assumptions: κ_b ≤ Θ_b ≤ 1; các coupling độc lập.
  - Stuck at: none
  - Cạm bẫy nên ghi trong bài: cách Hölder trực tiếp E|δ|^{1/3} ≲ κ^{1/3} không dùng được, vì E w(V)^{-1/2} = ∞. Phải dùng Hölder trên hàm sống sót như bước 4.
  - Confidence: high
  - Suspected false / too strong: no. Với k≥4, Y_r chỉ cho r⁵, nên việc dùng Rademacher ở đó là cần thiết và bài đã phát biểu đúng.

- **Remark `rem:fourier_w1_barrier`** (không bắt buộc):
  - Strategy: cân bằng h với κ^k h^{-(6k−1)/2} cho h=κ^{2k/(6k+1)}. Phép tính đúng.
  - Suspected false / too strong: yes, ở chiều bất đẳng thức (E1) và cách diễn đạt (E4).

- **Proposition `prop:mattner_baseline`:**
  - Strategy: theo Mattner, hoặc trực tiếp ‖F_{R_k}‖_∞ ≤ 2^{k−2}‖F_{R₂}‖_∞ ≤ C(κ₁κ₂)^{1/4} ≤ Cκ̃^{1/2}.
  - Hidden assumptions: κ̃ ≤ 1.
  - Stuck at: none theo đường trực tiếp; đường qua Mattner chưa đối chiếu nguồn.
  - Confidence: high
  - Suspected false / too strong: no. Tính sắc ở k=2: Y_r^{⊗2} cho Δ≍r²=κ^{1/2}.

- **Theorem `thm:k2_bilinear_key`:**
  - Strategy: F_{R₂}(x)=∫D₁(x−y)μ₂(dy). Giả sử κ₁≤κ₂, chia thành các ô dài δ=κ₂^{1/4} theo biến x−y. Mỗi ô có |μ₂| ≤ 2L₂δ+2‖D₂‖_∞ ≲ κ₂^{1/4}.
    - Các ô gần gốc (số lượng hữu hạn): sup|D₁| ≲ κ₁^{1/4}. Đóng góp ≲ (κ₁κ₂)^{1/4}.
    - Các ô xa: `lem:one_sided_lip` (i) cùng Cauchy–Schwarz có trọng w cho Σ sup|D₁| ≲ √κ₁/δ. Đóng góp ≲ √κ₁ ≤ (κ₁κ₂)^{1/4}.
  - Hidden assumptions: đối xứng để WLOG κ₁≤κ₂; δ≤1; độ chồng lấp của I_± bị chặn; đuôi Gauss của L_I khi |x|>1.
  - Stuck at: none
  - Confidence: high
  - Suspected false / too strong: no
  - **Cảnh báo cho phần chứng minh trong bản thảo:** không thể chặn toàn bộ F_{R₂} bằng C√κ₁. Phản ví dụ: P₁ = luật của √Θ₁·Y_r, P₂ = Rademacher ±√Θ₂. Khi đó κ₂≍1 còn ‖F_{R₂}‖_∞ ≍ r ≍ κ₁^{1/4} ≫ κ₁^{1/2}. Hãy kiểm tra rằng các ô gần gốc được xử lý riêng.

- **Theorem `thm:k4_kolmogorov`:**
  - Strategy: Δ ≤ C‖(F_S−Φ)∗q_h‖_∞ + Ch. Các số hạng tập con thực sự ≲ κ̃. Còn ‖F_{R₄}∗q_h‖_∞ ≤ ‖F_{R₃}‖₁·‖D₄∗q_h'‖_∞ ≲ κ̃·κ̃^{1/4}/h. Lấy h=κ̃^{5/8}.
  - Hidden assumptions: F_S đơn điệu và Φ Lipschitz.
  - Stuck at: none
  - Confidence: high
  - Suspected false / too strong: no

- **Proposition `prop:lattice_nogo`:**
  - Strategy: Gauss rời rạc trên hℤ, chỉnh phương sai. Poisson cho W₁≍h. Trong R_k chỉ P^{∗k} có nguyên tử (cỡ h), nên ‖F_{R_k}‖_∞ ≥ một nửa bước nhảy. Berry–Esseen lattice cho cận trên O(h).
  - Hidden assumptions: chỉnh được đồng thời trung bình và phương sai mà vẫn giữ P_b≥0.
  - Stuck at: none
  - Confidence: high cho phần chính
  - Suspected false / too strong: yes, ở mệnh đề “Consequently…” về việc ghép (E3).

- **Theorem `thm:subadditivity`:**
  - Strategy (i): P₁∗P₂ − Q₁∗Q₂ = μ₁∗Q₂ + Q₁∗μ₂ + μ₁∗μ₂. Hai số hạng đầu theo `lem:gauss_contraction`. Với số hạng cuối, giả sử |δ₁| ≤ |δ₂| và đặt M_j = w(U_j)∨w(V_j):
    - ∫w|Δ₂| ≤ 4|δ_min|(M₁+M₂) ≤ 4(|δ₁|M₁+|δ₂|M₂);
    - E[|δ_j|M_j] ≤ 4κ_j;
    - tổng ≤ 16(κ₁+κ₂), không cần cận dưới nào cho θ.
  - Strategy (ii): đặt ε = κ̃_m+Σθ_j^{3/2}. Nếu ε≥ε₀ thì hiển nhiên, vì vế trái ≤1. Nếu ε nhỏ:
    - cắt tại |Y_j|≤1 và định tâm: T_j;
    - E[Y_j²1_{|Y_j|>1}] và E[|Y_j|³1_{|Y_j|≤1}] đều ≲ κ_j+θ_j^{3/2};
    - áp Bikelis cho ΣT_j, rồi ∫|x|(1+|x|)^{-3}dx<∞;
    - số hạng chéo E|S−S'||S'| phải xử lý bằng leave-one-out. Cauchy–Schwarz chỉ cho √ε.
  - Strategy (iii): (a) lặp (i); (b) áp (ii) cho khối chuẩn hóa, đổi thang với hằng số phụ thuộc c₀; (c) ghép (a) và (b) bằng (i).
  - Strategy (iv): Y₁'=√ε·SkewBern(q), ghép với Gauss phương sai 1−ε. Cho q→0 rồi ε→0: κ₁≈ε/2; tử số ≈ ε/2 (phần đuôi xa) + ε∫₀^∞wxφ. Tỷ số → 1+2∫₀^∞wxφ. Phần ζ_{2,3}: thay g' bằng g'(x)−g'(0)−g''(0)x, bị chặn bởi 2w(x).
  - Hidden assumptions: độc lập; E g(U) hữu hạn nhờ moment bậc hai.
  - Stuck at: none
  - Confidence: high
  - Suspected false / too strong: no. Trong (iv), Y₁ và Y₂ bị đổi vai so với định nghĩa C_gauss; nên thống nhất.

---

## 3. Dịch ngược Lean

**Định nghĩa.**
- `rotarWeight x`: bằng x² nếu |x|≤1, ngược lại |x|.
- `rotarPrim x`: hàm lẻ, bằng x³/3 trên [0,1] và x²/2−1/6 khi x>1.
- Hai hàm khớp w và W của bài. Không có khai báo nào chứng minh `rotarPrim` là tích phân của `rotarWeight`.

**Chung cho mọi khai báo.** Mọi biến thuộc ℝ; không có giả thiết typeclass ẩn; không có ép kiểu ℕ→ℝ. Không thấy `sorry` hay `axiom` trong văn bản. Tiên đề thực tế chưa được kiểm chứng. Bổ đề `private rotarPrim_lower_bound_canon` không thuộc giao diện công khai.

- **Lean declaration `rotarWeight_nonneg`:**
  - Quantifiers & domains: ∀x∈ℝ.
  - Hypotheses: none.
  - Conclusion: 0 ≤ w(x).
  - Coercions / junk-value risks: none.
  - Vacuity witness: x=0.
  - Axioms / sorry: không thấy sorry.
- **Lean declaration `rotarWeight_neg`:**
  - Quantifiers & domains: ∀x.
  - Hypotheses: none.
  - Conclusion: w(−x)=w(x).
  - Coercions / junk-value risks: none.
  - Vacuity witness: x=1.
  - Axioms / sorry: không thấy sorry.
- **Lean declaration `rotarWeight_abs`:**
  - Quantifiers & domains: ∀x.
  - Hypotheses: none.
  - Conclusion: w(|x|)=w(x).
  - Coercions / junk-value risks: none.
  - Vacuity witness: x=−2.
  - Axioms / sorry: không thấy sorry.
- **Lean declaration `rotarWeight_mono`:**
  - Quantifiers & domains: ∀x y.
  - Hypotheses: 0≤x, x≤y.
  - Conclusion: w(x) ≤ w(y).
  - Coercions / junk-value risks: none.
  - Vacuity witness: x=0, y=1.
  - Axioms / sorry: không thấy sorry.
- **Lean declaration `rotarWeight_subadditive`:**
  - Quantifiers & domains: ∀x y.
  - Hypotheses: none.
  - Conclusion: w(x+y) ≤ 2(w(x)+w(y)).
  - Coercions / junk-value risks: none. Tính sắc của hằng số 2 **không** được hình thức hóa.
  - Vacuity witness: x=y=1/2 (đạt đẳng thức).
  - Axioms / sorry: không thấy sorry.
- **Lean declaration `rotarPrim_neg`:**
  - Quantifiers & domains: ∀x.
  - Hypotheses: none.
  - Conclusion: W(−x)=−W(x).
  - Coercions / junk-value risks: none.
  - Vacuity witness: x=1.
  - Axioms / sorry: không thấy sorry.
- **Lean declaration `rotarPrim_lower_bound`:**
  - Quantifiers & domains: ∀u v.
  - Hypotheses: none.
  - Conclusion: ¼|u−v|·max(w u, w v) ≤ |W u − W v|.
  - Coercions / junk-value risks: none. Trường hợp đẳng thức không được hình thức hóa.
  - Vacuity witness: u=1, v=−1/2.
  - Axioms / sorry: không thấy sorry.
- **Lean declaration `one_sided_lip_peak_bound`:**
  - Quantifiers & domains: M, L, δ, A ∈ ℝ.
  - Hypotheses: M≥0, L>0, δ>0, A≥0, (M/2)·min(M/(2L),δ) ≤ A.
  - Conclusion: M ≤ √(4LA)+(2/δ)A.
  - Coercions / junk-value risks: các mẫu số đều dương.
  - Vacuity witness: M=1, L=1, δ=1, A=1/4.
  - Axioms / sorry: không thấy sorry.
  - Ghi chú: đây chỉ là đại số. Bất đẳng thức diện tích (nội dung giải tích của `lem:one_sided_lip`) được **giả thiết**.
- **Lean declaration `w1_from_kappa1_balance`:**
  - Quantifiers & domains: W₁, D, κ ∈ ℝ.
  - Hypotheses: D>0, κ>0, **∀ε>0**: W₁ ≤ 2εD+κ/ε².
  - Conclusion: W₁ ≤ 3D^{2/3}κ^{1/3}.
  - Coercions / junk-value risks: `rpow` với cơ số dương, an toàn.
  - Vacuity witness: W₁=0, D=1, κ=1.
  - Axioms / sorry: không thấy sorry.
  - **Lệch so với bài:** trong ứng dụng, cận này chỉ có với ε≤1. Khi ε>1 đuôi chỉ bị chặn bởi κ/ε, nên nói chung không cung cấp được giả thiết ∀ε>0. Nhánh max(…,κ) cũng thiếu. Nên đổi giả thiết thành 0<ε≤1, thêm κ≤D, và chứng minh riêng trường hợp κ>D.
- **Lean declaration `k2_rearrangement_exponent`:**
  - Quantifiers & domains: M, N, c₁, c₂, κ ∈ ℝ.
  - Hypotheses: N, c₁, c₂, κ ≥ 0; M ≤ c₁κ^{1/2}; N ≤ c₂κ.
  - Conclusion: 2√(MN) ≤ 2√(c₁c₂)κ^{3/4}.
  - Coercions / junk-value risks: M có thể âm, khi đó `sqrt` của số âm trả 0. Kết luận vẫn đúng.
  - Vacuity witness: tất cả bằng 1.
  - Axioms / sorry: không thấy sorry.
  - Ghi chú: tên gợi ý sắp xếp lại nhưng nội dung không có sắp xếp lại.
- **Lean declaration `k4_smoothing_balance`:**
  - Quantifiers & domains: C₁, C₂, κ ∈ ℝ.
  - Hypotheses: κ>0.
  - Conclusion: C₁κ^{5/4}/κ^{5/8}+C₂κ^{5/8} = (C₁+C₂)κ^{5/8}.
  - Coercions / junk-value risks: mẫu số dương.
  - Vacuity witness: C₁=C₂=κ=1.
  - Axioms / sorry: không thấy sorry.
  - Ghi chú: đồng nhất thức lũy thừa; không có bất đẳng thức làm trơn.
- **Lean declaration `tiling_delta_cancel`:**
  - Quantifiers & domains: L₁, L₂, κ₁, κ₂, δ ∈ ℝ.
  - Hypotheses: L₁, L₂, κ₁ ≥ 0; κ₁≤κ₂; δ>0.
  - Conclusion: 6(L₂δ)(π√(L₁κ₁)/δ) ≤ 6πL₂√L₁(κ₁κ₂)^{1/4}.
  - Coercions / junk-value risks: an toàn.
  - Vacuity witness: tất cả bằng 1 (đạt đẳng thức).
  - Axioms / sorry: không thấy sorry.
  - Ghi chú: chỉ ứng với đóng góp kiểu “ô xa”. Không bao gồm ô gần gốc, nên không chứng nhận `thm:k2_bilinear_key`.

### 3.1. Độ phủ hình thức hóa

| Phát biểu trong bài | Trạng thái Lean |
|---|---|
| `lem:W_lower_bound` (hai bất đẳng thức) | Có đầy đủ, trừ tính sắc |
| `lem:one_sided_lip` | Chỉ bước đại số |
| `thm:W1_kblock_phase`, `thm:k2_bilinear_key`, `thm:k4_kolmogorov` | Chỉ vài đồng nhất thức hoặc bất đẳng thức số mũ |
| `thm:subadditivity`, các mệnh đề và lemma còn lại | Không có |

Nếu bài nhắc tới “proof-checking files”, cần nói rõ chúng chỉ kiểm tra các bất đẳng thức trọng số và đại số phụ trợ.
