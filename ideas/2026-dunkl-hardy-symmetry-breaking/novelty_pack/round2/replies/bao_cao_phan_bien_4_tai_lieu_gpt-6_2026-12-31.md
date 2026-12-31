# BÁO CÁO PHẢN BIỆN ĐỘC LẬP VÀ TỔNG HỢP 4 TÀI LIỆU

<!-- reviewer-model: GPT-6 -->
<!-- review-date: 2026-12-31 -->
<!-- scope: three Rotar-k-block packs + one Dunkl-Hardy blind novelty pack -->

## 0. Phạm vi, phương pháp và kết luận điều hành

Báo cáo này phản biện bốn pack nguồn:

1. `02_blind_reconstruction_pack.md` — Rotar–k-block, Round 3, Tier 1 (định nghĩa, định lý, bổ đề; yêu cầu dựng lại chứng minh).
2. `02_blind_tier0_pack.md` — cùng bài Rotar–k-block, Round 3, Tier 0 (giả thiết và định lý tiêu đề).
3. `03_lean_backtranslation_pack.md` — cùng bài Rotar–k-block, Round 3 (đọc ngược chữ ký Lean và kiểm tra mức độ formalization).
4. `02_blind_novelty_probe.md` — Dunkl–Hardy symmetry breaking, Round 2 (blind novelty và counterexample probe).

Ba pack đầu là ba lát cắt của **cùng một bản thảo** về xấp xỉ chuẩn với truncated Rotar functional; không nên tính chúng thành ba kết quả nghiên cứu độc lập. Pack thứ tư là một chương trình toán học khác, thuộc Dunkl analysis. Vì vậy, báo cáo giữ hai dự án tách biệt, rồi mới so sánh về chất lượng lập luận và mức độ sẵn sàng công bố.

**Kết luận điều hành:**

- **Rotar–k-block:** có ý tưởng thực sự đáng theo đuổi, nhất là các bất đẳng thức đa tuyến tính trong không gian thực và phép nâng số mũ Kolmogorov bằng smoothing đệ quy. Tuy nhiên, những kết quả quyết định (đặc biệt bilinear remainder, lattice no-go, block lift và các hằng số tường minh) chưa thể được xác nhận chỉ từ statement pack. Rủi ro lớn nhất là gánh nặng chứng minh và việc chuyển từ block-level sang summand-level functional. Lean pack hiện chỉ formalize một số bổ đề giải tích sơ cấp, không xác nhận các định lý xác suất chính.
- **Dunkl–Hardy:** có cấu trúc đẹp và nhiều hệ quả có vẻ đúng theo phân rã h-harmonic. Nhưng **Main Theorem 1(2) có một phản ví dụ cấu trúc rất mạnh**: chọn thế không âm bằng trị riêng cơ bản của toán tử xuyên tâm trên shell. Khi đó bất đẳng thức xuyên tâm đạt ngưỡng, trong khi một mode góc có defect âm làm bất đẳng thức đầy đủ thất bại. Do đó mệnh đề “với mọi W≥0, (C)⇒(A)” không thể đúng như đang viết nếu V thực sự vi phạm ngưỡng ở một khoảng mở. Đây là điểm phải sửa trước khi bàn novelty.
- Novelty của Dunkl–Hardy phải được định vị cẩn thận vì bài Nguyen–Nguyen–Pham, *Hardy inequalities with Bessel pair for Dunkl operator*, đã xuất bản năm 2025 và đã có h-harmonic expansion, Bessel-pair identity và symmetrization cho hàm tổng quát. Phần mới tiềm năng không phải “Bessel-pair Hardy trong Dunkl setting” nói chung, mà là ngưỡng phổ chính xác, phân biệt Beurling–Deny/Markov với radial symmetrization, và các hằng số shell/điểm giao mode — nếu chứng minh được.

**Thứ tự ưu tiên:** (1) sửa/loại Main Theorem 1(2) của Dunkl; (2) xác minh toàn bộ chứng minh của các định lý lõi Rotar; (3) tách rõ formal verification khỏi proof verification; (4) làm sạch phát biểu, điều kiện biên và phụ thuộc hằng số; (5) sau đó mới chốt novelty và chọn tạp chí.

---

# PHẦN I — DỰ ÁN ROTAR–k-BLOCK

## 1. Tổng quan nhận diện và prior art

### 1.1. Điều gì là chuẩn / đã có nền tảng rõ ràng

Các thành phần sau không tự thân tạo novelty:

- Vallender identity: trên trục thực, W₁ bằng tích phân L¹ của hiệu CDF; đây là công cụ cổ điển, không phải đóng góp mới. Tham chiếu xác minh được: S. S. Vallender, “Calculation of the Wasserstein Distance Between Probability Distributions on the Line”, *Theory of Probability and its Applications* 18 (1974), 784–786, DOI `10.1137/1118101`.
- Bergström/telescoping convolution expansion, Gaussian replacement từng khối, quantile coupling, finite differences, rearrangement inequalities và Gaussian smoothing đều là các kỹ thuật quen thuộc. Novelty nếu có nằm ở cách kết hợp để lấy đúng số mũ, zero-log và hằng số đồng đều.
- Truncated Rotar functional là một functional không thuần nhất được thiết kế để còn hữu hạn dưới moment bậc hai. Tính hữu hạn và các bound thô từ moment bậc hai là bước chuẩn; các so sánh sắc hơn mới là nội dung cần bảo vệ.
- Mattner đã có kết quả convolution inequality cho Kolmogorov distance dựa trên W₁ và các nhân Lipschitz; bài xuất bản năm 2024: L. Mattner, “A convolution inequality, yielding a sharper Berry–Esseen theorem for summands Zolotarev-close to normal”, *Theory of Probability and Mathematical Statistics* 111, 45–122, DOI `10.1090/tpms/1217`. Vì vậy baseline 1/2 trong bản thảo là một hệ quả so sánh/ứng dụng, không nên trình bày như một khám phá độc lập.

### 1.2. Những điểm có thể có novelty thực chất

1. Sharp W₁ exponent ladder `min((k+1)/4,1)` cho k block chỉ dưới moment bậc hai, với zero logarithm và matching lower bounds.
2. Unconditional geometric-mean bilinear estimate cho signed convolution remainder R₂, không cần stochastic ordering.
3. Recursive Kolmogorov exponents `e_k=(1+e_{k-3})/2`, vượt 1/2 từ k≥4 và tiến tới 1.
4. Phân tích chính xác vì sao functional ở mức block không tự động chuyển thành functional mức summand; ba regime block-lift và lower bound cho hằng số subadditivity.

Tuy nhiên, các điểm trên chỉ có giá trị nếu từng estimate thật sự đúng với đúng lớp phân phối, đúng chuẩn và đúng phụ thuộc hằng số. Các pack hiện chỉ cung cấp statements và một phần helper Lean, không có proof measure-theoretic/probabilistic để kiểm tra hết.

## 2. Phản biện riêng từng tài liệu Rotar

### 2.1. `02_blind_reconstruction_pack.md` — Tier 1

**Vai trò:** nguồn đầy đủ nhất để audit proof strategy. Có định nghĩa, các định lý chính, các lemma phụ, phần mô tả proof và helper statements.

#### A. Lemma `lem:W_lower_bound`

- Phát biểu: `w(x+y)≤2(w(x)+w(y))` và `|W(u)-W(v)|≥(1/4)|u-v|max(w(u),w(v))`, với hằng số sắc.
- Nhận xét: hợp lý; primitive W là C¹ và `W'=w`, kể cả tại ±1 vì hai nhánh khớp đạo hàm. Các trường hợp đẳng thức nêu ra có thể kiểm tra trực tiếp.
- Điểm phải trình bày: chứng minh sắc cần chia miền theo |u|, |v| so với 1 và dấu của u,v. Không nên chỉ nói “elementary”. Cần kiểm tra chính xác toàn bộ trường hợp khi một điểm nằm trong [-1,1], điểm kia ở ngoài; đây là nơi dễ bỏ sót dấu.
- Đánh giá: **độ tin cậy cao về tính đúng**, novelty thấp; là công cụ kỹ thuật nền.

#### B. Theorem `thm:W1_kblock_phase`

- Ý tưởng proof có vẻ đúng hướng: Bergström expansion tách các proper-subset terms khỏi signed remainder; quantile coupling biến CDF difference thành finite differences; primitive lower bound và reverse rearrangement chuyển các tích sai khác thành tích các κ_b.
- Các số mũ: k=1 là 1/2; k=2 là 3/4; k≥3 bão hòa tuyến tính. Công thức `min((k+1)/4,1)` nhất quán với các trường hợp.
- **Điểm cần chứng minh rất kỹ:** (i) mọi tích hữu hạn sai phân được kiểm soát đồng đều bằng các κ_b; (ii) reverse Hardy–Littlewood được áp dụng cho đúng rearrangements và đúng thứ tự độc lập; (iii) các constant trong bounds R₂, R₃ không phụ thuộc luật phân phối ngoài L_b; (iv) khi nâng từ R₃ lên R_j, total variation của mỗi `P_b-Q_b` là ≤2 và không phát sinh hệ số thiếu.
- **Lower bound:** local surgery `Y_r` phải chứng minh đồng thời `κ(Y_r,Z)=Θ(r⁴)` và sai số W₁ sau k-fold convolution là `Θ(r^{k+1})`, không chỉ Ω. Cần kiểm soát phần đuôi và các số hạng bậc cao trong khai triển. Rademacher lattice lower bound cho trần số mũ 1 cũng cần chứng minh block functional thật sự `Θ(m^{-1/2})` trong cách chuẩn hóa đang dùng.
- **Điểm trình bày:** câu “for any j≥2 … variances Θ_b∈[c₀,1] (not necessarily summing to 1)” phải tách rõ khỏi setting k-block có tổng variance bằng 1. Công thức `R_j` có ý nghĩa cho bất kỳ tổng variance, nhưng mọi hằng số phải được kiểm tra theo đúng phạm vi `L_b`.
- Đánh giá: **potentially strong; proof risk high**. Đây là trụ cột W₁ của bài.

#### C. Proposition `prop:mattner_baseline`

- Hệ quả 1/2 từ Mattner + single-block W₁ estimate là hợp lý về mặt chiến lược.
- Cần kiểm tra đúng phiên bản theorem của Mattner được dùng: đối tượng là CDF của convolution, các nhân Gaussian có Lipschitz/đạo hàm bậc hai bị chặn thế nào, và cách chuẩn hóa tổng phương sai. Không được dùng một theorem có giả thiết Lipschitz không đúng với các Gaussian block nếu các phương sai chỉ có lower bound c₀.
- Câu thay thế “Alternatively … directly from Theorem k2 and Lemma proper subsets” cần proof thật; không thể xem là một chứng minh độc lập nếu lemma proper-subsets lại phụ thuộc cùng estimates đang cần chứng minh.
- Đánh giá: **incremental / standard baseline**.

#### D. Proposition `prop:kolmogorov_lower`

- Local surgery lower bound `Δ=Ω(r^k)` tương ứng `κ_blk=Θ(r⁴)` cho exponent ceiling k/4 là hợp lý về heuristic.
- Lattice lower bound cho trần 1 là nhạy cảm: phải nêu rõ cách chọn lattice laws, shift, variance correction và chứng minh signed convolution remainder có supremum norm thật sự cỡ h, không bị triệt tiêu do convolution. Statement hiện tại chỉ nói “there exist” mà không mô tả construction, khiến độc giả chưa thể kiểm tra.
- Đánh giá: **có thể đúng nhưng thiếu witness cụ thể trong statement**.

#### E. Theorem `thm:k2_bilinear_key`

- Đây là một trong các kết quả có giá trị nhất. Geometric mean `(κ₁κ₂)^{1/4}` mạnh hơn bound arithmetic mean khi κ₁ và κ₂ rất mất cân bằng.
- Phản ví dụ ghi trong bản thảo (một block là local surgery, block kia là Rademacher) giải thích hợp lý vì sao không thể thay bằng `min(κ₁,κ₂)^{1/2}`.
- **Điểm dễ hỏng:** chứng minh tile-by-tile phải xử lý chính xác các jump atoms của CDF; dùng sup density `L_b` cho Gaussian nhưng phân phối P_b có thể là lattice/atomic. Phải chứng minh mọi rearrangement/tiling sum hội tụ và không phụ thuộc vị trí lưới hoặc shift. “Zero-log” cần được kiểm tra trong bước tổng theo tile; đây là chỗ dễ ẩn một logarithm.
- Điều kiện `Θ_b∈[c₀,1]` không yêu cầu `Θ₁+Θ₂=1`; điều này có vẻ có chủ đích, nhưng mọi bound phải bất biến/đúng khi tổng variance lớn hơn 1 (tối đa 2). Nếu proof dùng `θ₁+θ₂≤1` của Gaussian contraction thì cần rescale hoặc bổ sung giả thiết. Đây là một mismatch cần kiểm tra trực tiếp.
- Đánh giá: **high-value, high-risk**; không được tuyên bố là đã xác lập nếu chưa có proof đầy đủ.

#### F. Theorem `thm:k4_kolmogorov`

- Recursion exponent là đúng đại số: `e₄=5/8`, `e₅=e₆=3/4`, `e₇=13/16`, `e₈=e₉=7/8`.
- Ý tưởng dùng `R_k=R₃*R_{k-3}` rồi Gaussian smoothing có thể tạo recurrence trung bình hóa số mũ.
- **Điểm phải audit:** (i) phân rã signed measure đúng; (ii) phần smoothing remainder có hệ số đồng đều chỉ phụ thuộc (k,c₀); (iii) khi `k-3=1`, dùng đúng bound Kolmogorov 1/4; khi `k-3=2,3`, dùng đúng baseline 1/2; (iv) mọi convolution với Gaussian có variance đủ lớn để có derivative bounds phụ thuộc c₀; (v) không mất log khi tối ưu h.
- Bản thảo đã thừa nhận không tối ưu cho từng k. Cần giữ tuyên bố này nổi bật; không nên gọi `e_k` là sharp exponent.
- Đánh giá: **novelty tiềm năng cao**, nhưng proof chain phức tạp.

#### G. Proposition `prop:lattice_nogo`

- Kết luận phương pháp luận được giới hạn hợp lý: nó chỉ loại các bound thuần W₁ có tổng bậc γ>1, không loại mọi phương pháp Wasserstein.
- Nhưng construction “lattice laws P_b supported on hZ+a, variance Θ_b, W₁(P_b,Q_b)=Θ(h), and ||F_Rk||∞=Θ(h)” là phần cốt yếu. Nếu chỉ có `W₁≈h` thì không suy ra signed remainder CDF không triệt tiêu; phải dựng cùng một pha lattice hoặc chỉ ra một điểm x mà tích sai phân vẫn cỡ h.
- Đánh giá: **weak-to-medium until explicit construction appears**.

#### H. Theorem `thm:subadditivity`

- (i) Two-summand subadditivity với constant `Cgc+16` là phần hữu ích; cần kiểm tra phép phân rã thành Gaussian contraction + remainder và điều kiện `θ₁+θ₂≤1` ở mọi lần áp dụng.
- (ii) Lyapunov-dominated estimate là dạng bound có thể chấp nhận, nhưng nó chứa `Σ θ_j^{3/2}` nên không tự nó cho bound chỉ theo κ. Cần giữ đúng nhãn “Lyapunov-dominated”, không quảng bá như subadditivity thuần.
- (iii) Ba regime block-lift là điểm thực dụng. Regime bounded block size có thể theo lặp hai-summand; regime Lyapunov cần áp dụng (ii) cho từng block; hybrid cần phân tách finite/non-Feller và Feller remainder. Các constant dependency nêu trong statement phải được proof giữ nguyên: (a) chỉ M_blk; (b) c₀,K_Lyap; (c) M_blk,c₀',K_Lyap.
- (iv) Lower bound `C₀≥C_gauss>1.9451967` là một điểm định lượng tốt. Tuy nhiên, cần phân biệt `C_gauss` (sup contraction ratio) với hằng số subadditivity toàn cục; ví dụ tiệm cận phải thỏa đúng mean, variance, tổng variance và κ>0 ở từng bước giới hạn.
- `ζ_{2,3}` contrast: cần định nghĩa rõ class test function, vì chỉ khống chế `||g''||∞` và `||g'''||∞` trong khi g có thể tăng bậc hai. Moment bậc hai đủ để kỳ vọng tồn tại, nhưng proof subadditivity cần xác nhận các phép dịch g(·+Y) vẫn ở đúng class.
- Đánh giá: **valuable structural result; several subclaims need separate proof certificates**.

#### I. Lemmas trong `04_proofs.tex`

- `lem:one_sided_lip`: phải chứng minh bound global từ local peak estimate, đặc biệt xử lý các interval ở xa 0 nơi w≈|x| và interval gần 0 nơi w≈x². Hằng số 192 cần được tái tạo từ covering/scale optimization, không chỉ đưa ra.
- `lem:proper_subsets`: vì A là proper, Gaussian complement có variance dương; đây là cơ chế smoothing. Cần ghi rõ `R_A` là signed measure khối lượng 0, CDF convolution được định nghĩa đúng và các chuẩn L∞/L¹ hữu hạn. Hằng số phụ thuộc c₀,j phải theo số block, không theo laws.
- `lem:lattice_w1_lb`: ý tưởng khoảng cách giữa jump và Gaussian CDF cho lower bound h là đúng; cần nêu quy ước lattice `hZ+a` và xử lý trường hợp atom ở biên [-1,1].
- `lem:gauss_contraction`: constant `Cgc≈6.596` là một estimate kỹ thuật, cần kiểm tra tích phân supremum `sup_{|s|≤1}|φ''(u-s)|` và phép chia miền. Cận dưới 6.60 có biên nhỏ, vì vậy số học phải được làm bằng interval arithmetic hoặc chứng minh analytic, không chỉ số thập phân.

### 2.2. `02_blind_tier0_pack.md` — Tier 0

Tier 0 lặp lại bốn headline theorem của Tier 1 và Assumption k-block. Vì cùng manuscript/hash, đây không phải một nguồn độc lập để xác nhận kết quả.

**Điểm mạnh:** statements được rút gọn đủ để đánh giá kiến trúc tổng thể; phân biệt block functional và summand functional đã được ghi nhận.

**Điểm yếu/rủi ro:**

- Tier 0 không có các lemma trung gian, nên một reviewer không thể xác nhận theorem chỉ từ tier này. Đặc biệt các định lý R₂, R₃ và smoothing recursion phụ thuộc vào các lemma local peak, proper-subset và Gaussian contraction.
- Theorem W₁ statement trộn hai loại setting: k-block chuẩn hóa tổng variance 1 và j-block tổng variance không nhất thiết 1. Nên tách thành một multilinear lemma độc lập và theorem normalized sum.
- Các lower bounds dùng cụm “sharp exponent” nhưng chỉ tại `c₀=1/k`; cần phát biểu chính xác đây là sharpness uniform over admissible class at the endpoint c₀=1/k, không phải sharpness với mọi c₀ cố định.
- Theorem subadditivity tuyên bố block lift trong ba regime nhưng vẫn để unconstrained lift là open. Phải bảo đảm abstract/title không làm người đọc hiểu nhầm là có universal block-to-summand transfer trong toàn bộ non-Feller class.

**Verdict Tier 0:** statement architecture is coherent, but it is not proof evidence. Chỉ dùng như executive summary, không dùng làm cơ sở để kết luận “đã chứng minh”.

### 2.3. `03_lean_backtranslation_pack.md` — Lean back-translation

**Những gì Lean code thực sự formalize trong file:**

- Tính không âm, đối xứng, đơn điệu của `rotarWeight`.
- Subadditivity của weight với constant 2.
- Tính lẻ của primitive `rotarPrim`.
- Sharp primitive lower bound với constant 1/4.
- Một one-sided Lipschitz peak estimate trừu tượng.
- Các phép cân bằng số mũ/đại số cho W₁, rearrangement và Kolmogorov recursion.
- Tính khả vi của `rotarPrim` và một số phép rút gọn đại số.

**Những gì không được formalize:**

- Không có probability measure, CDF, quantile coupling, independent random variables, signed convolution, Gaussian smoothing, Tonelli/Fubini, rearrangement theorem hay measure-theoretic proof của các main theorem trong namespace Statements.
- `Statements.lean` rỗng ngoài imports và namespace. Do đó không có formal statement của các headline theorems trong Lean.
- `#print axioms` chỉ xuất lệnh yêu cầu Lean in axiom dependencies; pack không đưa output thực tế của lệnh, cũng không có log build `lake env lean`. Vì thế từ pack này chỉ có thể nói source code hiển thị không có `sorry`, không thể xác nhận module compile hoặc theorem dependencies thực tế.

**Các vấn đề về formalization scope:**

- Các lemma `w1_from_kappa1_balance`, `k2_rearrangement_exponent`, `k2_rearrangement_exponent_symm`, `kolmogorov_recursion_balance`, `k4_smoothing_balance`, `tiling_delta_cancel` chỉ chứng minh các hệ quả đại số từ hypotheses đã được giả định. Chúng không chứng minh hypotheses analytic/probabilistic đó.
- `one_sided_lip_peak_bound` formalizes một implication trừu tượng với `harea`; nó không formalize việc suy ra `harea` từ truncated Rotar integral và một-sided CDF regularity.
- `rotarPrim_lower_bound` là helper có giá trị, nhưng không đủ để chứng minh finite-difference rearrangement theorem.

**Verdict Lean:** formalization có ích như kiểm tra kernel real-analysis, nhưng **không được mô tả là formal verification của paper**. Mô tả chính xác: “Lean checks selected auxiliary real-variable inequalities and exponent-balancing steps; main probabilistic and measure-theoretic results remain informal.”

## 3. Rủi ro chung của dự án Rotar và khuyến nghị

1. **Block vs summand:** Đây là điểm logic trung tâm. Các theorem W₁/Kolmogorov được chứng minh theo `κ_blk`; không được viết abstract như thể luôn có bound theo `κ_m`. Chỉ có ba regime lift đã nêu, còn unconstrained lift vẫn open.
2. **Sharpness:** Phân biệt sharp exponent theo class, sharp constant và rate được chứng minh. Không gọi hằng số explicit là optimal khi chính manuscript nói không tối ưu.
3. **Independence:** Mọi quantile coupling giữa từng block có thể xây trên các uniform độc lập; không được ghép các coupling theo cách phá independence của block sums.
4. **Signed measures:** Remainder R_k không phải probability measure. Mọi CDF notation, convolution và norm cần định nghĩa cho finite signed measures, kèm total mass zero.
5. **Moment assumptions:** Chỉ có L². Tránh vô tình dùng third moment trong Taylor expansion, Stein bound hoặc Fubini; mọi tích phân có trọng số phải được domination rõ.
6. **Constant audit:** Kiểm tra mọi constant và dependence: `c₀`, k, L_b, M_blk, K_Lyap. Đặc biệt `Cgc<6.60`, `Csub,2<22.60`, 192, 48 và exponent recurrence.
7. **Publication positioning:** Bài có thể mạnh nếu các kết quả real-space mới được chứng minh đầy đủ. Nhưng một phần đáng kể là công cụ cổ điển và một số bound chỉ là baseline/technical support.

**Đánh giá Rotar tổng thể:** `PARTIALLY NEW / PROOF-DEPENDENT`. Novelty tiềm năng tốt; mức độ sẵn sàng công bố chưa cao nếu chưa có proof hoàn chỉnh và kiểm tra constants độc lập.

---

# PHẦN II — DỰ ÁN DUNKL–HARDY SYMMETRY BREAKING

## 4. Blind verdict

**SUSPECTED FALSE** — theo đúng statement pack hiện tại, Main Theorem 1(2) dường như sai. Các phần còn lại có nhiều cấu trúc hợp lý, nhưng novelty tổng thể chỉ có thể là một mở rộng phổ-sắc của lý thuyết Bessel-pair/symmetrization đã có, không phải việc đưa Bessel pairs vào Dunkl setting lần đầu.

## 5. Independent prior-art recognition

### 5.1. Bessel-pair Hardy trong Dunkl setting đã có

Bài sau đã xuất bản trước Round 2:

- Duy Tuan Nguyen, Phong Van Nguyen, Hien Thi Thu Pham, “Hardy inequalities with Bessel pair for Dunkl operator”, *Advanced Nonlinear Studies* 25(4) (2025), 1127–1141, DOI `10.1515/ans-2023-0198`.
- Bài này đã dùng h-harmonic expansion; đã nêu Theorem 1.1 cho hàm tổng quát; đã có bất đẳng thức khi `V'≤0`; và đã thiết lập Bessel-pair Hardy identity/symmetrization cho Dunkl operators. Vì vậy, Corollary 1 của pack mới phải định vị như một mở rộng định lượng của điều kiện `V'≤0`, chứ không thể tuyên bố novelty ở Bessel-pair Hardy nói chung.
- Cùng bài 2025 đã ghi nhận h-harmonic eigenvalues `λ_n=n(n+d_k-2)` và phân rã theo mode. Vì thế joint h-harmonic diagonalization là công cụ chuẩn trong lĩnh vực này.

Tài liệu nền liên quan:

- Lyu, Jin, Shen & Tang (2023), “Weighted Hardy–Rellich Inequality for Dunkl Operators”, *Mathematics* 11(6), 1487, DOI `10.3390/math11061487` — weighted Hardy–Rellich inequalities dựa trên spherical h-harmonic decomposition.
- Các kết quả cổ điển về Dunkl operators, h-harmonics, Dunkl Laplacian và polar decomposition là nền tảng, không phải novelty.

### 5.2. Những hướng có thể mới

1. Tính toán central reflection operator `S_k` trên từng irreducible isotypic component và liên hệ chính xác eigenvalue μχ với degree n.
2. Ngưỡng `αcrit=(d_k-1)/||M_k||` và xác định mode đầu tiên gây phá đối xứng.
3. Tách hai ngưỡng khác nhau: Beurling–Deny/Markov threshold 1 và radial symmetrization threshold αcrit.
4. Exact power-weighted constants và shell extremizers với mode crossing.

Đây là những điểm có thể tạo bài độc lập nếu các identity và counterexample được làm kín.

## 6. Audit từng mệnh đề

### 6.1. Proposition 1 — Weighted Dunkl energy identities

**(a) Joint diagonalization.**

- `S_k=Σ k(α)(I-σ_α)` là phần tử central của group algebra vì hệ số k bất biến dưới conjugation và tổng chạy trên các reflection. Do đó Schur lemma cho scalar action trên irreducible G-modules; eigenvalue `μχ` là thực và nằm trong [0,2γ_k] vì mỗi reflection có eigenvalues ±1.
- H-harmonic decomposition theo degree n và angular eigenvalue `λ_n=n(n+d_k-2)` là chuẩn. Identity có vẻ thu được từ công thức phân rã năng lượng Dunkl và tích phân từng phần theo r.
- Cần làm rõ `χ` là irreducible complex character xuất hiện trong restriction của `P_n`; nếu `P_{n,χ}` là isotypic component thì phải dùng đúng convention cho character multiplicity và dimension. Không được viết tổng trên mọi χ như thể tất cả đều xuất hiện.
- `V∈AC_loc` đủ cho tích phân theo phần trên compact radial support, nhưng cần chỉ ra V' khả tích trên compact và series term-by-term có domination. Absolute convergence của ba chỉ số (n,χ,j) cần chứng minh qua Sobolev/angular energy, không chỉ Parseval đơn thuần.

**(b) Integrated jump-kernel identity.**

- Công thức có cấu trúc hợp lý: local gradient energy cộng jump terms, và hệ số chứa `V/r²` cùng `-V'/r` do tích phân chéo với radial weight.
- Local integrability gần reflection hyperplane được giải thích bằng `u(x)-u(σ_αx)=O(<α,x>)` với smooth u. Với Lipschitz u, bound tương tự đúng theo khoảng cách Euclidean đến hyperplane, nhưng cần dùng representative Lipschitz và xác nhận tích phân với Dunkl weight.
- Dấu của `-V'/r` là then chốt; nên kiểm tra độc lập trong rank-one `A₁` bằng khai triển trực tiếp `T u=u'+k(u(x)-u(-x))/x`.

**(c) Extension to Lip_c và H^1_{k,0}.**

- Extension Lip_c có thể đúng qua approximation và dominated convergence, miễn support nằm compact trong Ω và V,V' bị chặn/tích phân được trên support.
- Phần mở rộng lên `H^1_{k,0}` hiện phát biểu quá nhanh. Phải chứng minh classical gradient `∇u` off hyperplanes và jump seminorm xuất hiện ở vế phải được kiểm soát bởi `||u||_{H_k^1}`. Đây không phải hệ quả hiển nhiên từ định nghĩa closure theo `∇_k`; cần một lemma coercivity/graph-norm hoặc approximation độc lập. Câu “even when k>1/2” là assertion kỹ thuật mạnh và cần chứng minh riêng.
- Đánh giá: phần (a),(b) **plausible**; phần (c) **proof gap đáng kể**.

### 6.2. Proposition 2 — First-mode spectral threshold

**(1) Cấu trúc của M_k.**

- `M_k` giao hoán với G vì là toán tử đối xứng G-invariant. Trên mỗi irreducible active component W_l, Schur lemma cho scalar; trace `2γ_l` suy ra scalar `2γ_l/N_l`. Trên V₀ nó bằng 0. Đây là lập luận chuẩn và có vẻ đúng.

**(2) Bound `μχ≤n||M_k||`.**

- Đây là estimate không hiển nhiên. Cần chứng minh từ action của reflections trên homogeneous polynomials bậc n, có thể qua biểu diễn của group algebra và tensor powers. Không thể suy ra chỉ từ `0≤μχ≤2γ`.
- Cần xác nhận đúng norm trên toàn ambient space khi active subsystem reducible; các component không hoạt động không được tạo thêm eigenvalue.

**(3) Công thức αcrit.**

- Nếu (2) đúng, `λ_n/μχ ≥ (n+d_k-2)/||M_k||`, và n=1 đạt `d_k-1` trên W_l có norm lớn nhất. Với n≥2, strictness cần xử lý riêng trường hợp N=1 vì P_n=0 với n≥2; statement đã ghi ngoại lệ N≥2.
- Công thức `αcrit≥1`, `αcrit=1 iff N=1` khi k≠0 có vẻ đúng từ `||M_k||≤2γ_k` và `d_k-1=N-1+2γ_k`.
- Khi G irreducible, `M_k=(2γ_k/N)I`, nên công thức rút gọn nêu trong pack đúng.
- Cần nêu rõ trường hợp `k≡0`: tập inf rỗng, quy ước +∞ hợp lý.

**(4) Classical values.**

- Các công thức A, B, D, I₂ và `Z₂^N` phù hợp với trace/projector computation. Cần kiểm tra quy ước short/long root và normalization của roots trong B_N; biểu thức M_k phụ thuộc vào projector `α⊗α/|α|²`, nên scaling root không ảnh hưởng nhưng phân loại short/long phải rõ.
- `A_{N-1}` trong ambient R^N có một chiều bất hoạt theo vector (1,…,1); công thức essential dimension N−1 khác ambient formula, pack đã phân biệt nhưng nên nhấn mạnh không được tráo N và N−1 trong d_k.
- Đánh giá: **một trong các kết quả mạnh nhất nếu inequality (2) được chứng minh**.

### 6.3. Main Theorem 1 — Symmetrization principle

**(1) Signed W: equivalence (i)–(iv).**

- Cơ chế đủ: từ Proposition 1, angular coefficient là `λ_n V/r² - μχ V'/r`. Điều kiện `rV'≤αcrit V` làm mọi coefficient không âm. Khi đó energy đầy đủ trội radial energy; do radial potential W, bất đẳng thức radial mở rộng mode-by-mode.
- Chiều cần: nếu điều kiện thất bại tại một r₀, chọn degree-1 mode đạt αcrit và một radial test function tập trung quanh r₀; khi đó angular defect âm. Có thể chọn W có dấu để tạo phân biệt giữa radial inequality và full energy inequality. Cần dựng W compact smooth để suy ra cả (iii),(iv), không chỉ W phân phối.
- Cần làm rõ A,B,C là các mệnh đề phụ thuộc W, và lượng từ “for every W, A iff B iff C” có nghĩa là ba mệnh đề tương đương với từng W cố định.
- Khi k=0, αcrit=∞ và Dunkl gradient là gradient thường; A/B tương đương theo phân rã gradient radial + angular, nên quy ước vacuous hợp lý.
- Đánh giá: **plausible, potentially sharp** nếu spectral estimate và energy identity được thiết lập.

**(2) Failure of necessity for W≥0 — phản ví dụ.**

Mệnh đề hiện tại nói rằng có một V vi phạm `rV'≤αcrit V` nhưng với mọi W≥0, bất đẳng thức radial (C) vẫn kéo theo bất đẳng thức đầy đủ (A). Mệnh đề này dường như **sai**.

Lập luận phản ví dụ:

1. Chọn trực tiếp `V(r)=r^β` trên shell hữu hạn, với `β>αcrit`. V dương, trơn trên `[r₁,r₂]` và vi phạm `rV'≤αcrit V` ở mọi điểm.
2. Chọn degree-1 isotypic mode đạt `λ₁^{ang}/μ=αcrit` (Proposition 2(3) khẳng định mode này tồn tại khi k≠0). Angular defect của mode đó là
   `q(r)=λ₁^{ang}V(r)/r²−μV'(r)/r=(λ₁^{ang}−βμ)r^{β−2}<0`
   trên toàn shell.
3. Xét toán tử xuyên tâm Dirichlet với form `Q₀(f)=∫V|f'|²r^{d_k−1}dr`. Gọi `Λ₁>0` là trị riêng cơ bản và `φ₁>0` trong shell là eigenfunction tương ứng.
4. Đặt `W(r)=Λ₁` (hằng số không âm). Rayleigh principle cho `Q₀(f)≥Λ₁∫|f|²r^{d_k−1}dr`, nên (C) đúng cho mọi radial test function.
5. Với `u(r,ξ)=φ₁(r)Y_{1,χ}(ξ)`, phần xuyên tâm trừ W-mass bằng 0, trong khi phần góc bằng `∫q(r)|φ₁(r)|²r^{d_k−1}dr<0`. Do đó (A) thất bại. Nếu eigenfunction chỉ thuộc form domain, xấp xỉ nó bằng compactly supported smooth radial profiles để thu được test function admissible vẫn cho giá trị âm.

Điểm then chốt: một radial inequality có thể ở đúng spectral threshold; không có “slack” dương đồng đều để hấp thụ một angular defect âm. Việc chỉ giả sử W≥0 không tạo ra slack đó. Do đó không thể suy ra (A) từ (C) chỉ bằng tính không âm của W.

**Yêu cầu sửa:** bỏ mệnh đề (2), hoặc bổ sung một điều kiện coercivity/slack định lượng, chẳng hạn `C` phải đúng với `W+η` cho một η>0 thích hợp và η phải lớn hơn negative part của angular defect. Không nên giữ tuyên bố “for every measurable W≥0” nếu không có một cơ chế loại trừ thế W tới hạn.

### 6.4. Main Theorem 2 — Beurling–Deny and Markov threshold

- Threshold `rV'≤V` độc lập với αcrit là hợp lý. Từ jump identity, chênh lệch giữa `E(|u|)` và `E(u)` chứa các jump-square differences; coefficient cần không âm cho mọi x. Hệ số hình học `|α|²r²/<α,x>²≥1` cho thấy điều kiện `rV'≤V` là đủ.
- Chiều cần đòi hỏi localization gần tia song song với root và lựa chọn u có dấu trái nhau tại cặp điểm phản xạ, để làm lộ hệ số nhỏ nhất. Cần chứng minh có thể cô lập một reflection contribution hoặc xử lý đồng thời các reflection khác.
- Markov property trên shell: normal contraction composition không có chain rule Dunkl đơn giản; cần dùng jump representation và local gradient contraction. Chứng minh necessity tương tự BD.
- Cần phân biệt “first Beurling–Deny inequality” (|u| contraction) với full normal-contraction property; đối với symmetric closed form, Markov property thường tương đương normal contractions nhưng cần xác định domain và closability rõ.
- Đánh giá: **plausible, but necessity/localization proof is delicate**.

### 6.5. Three-regime separation for V=r^α

- Với power weight, điều kiện BD thành α≤1; symmetrization signed-W threshold thành α≤αcrit. Với N≥2, αcrit>1 nên có regime II. Đây là một cách phân loại rõ ràng và có thể mới.
- Regime III nói “power-weighted Hardy constants break radial symmetry”: cần xác định chính xác constant nào — best constant `C_Dunkl(α)` trên toàn punctured space, hay shell constant? Không nên dùng cụm chung nếu không nêu functional.
- Đánh giá: **good conceptual result, follows from prior propositions**.

### 6.6. Corollary 1 — Bessel-pair inequality with angular defect

- Ground-state transform radial mode là chuẩn: từ ODE `(r^{d_k−1}Vφ')'+r^{d_k−1}Wφ=0`, ta có identity radial energy trừ W mass bằng `∫V|φ∂r(u/φ)|²`.
- Cộng angular modes cho thêm `λ_n V/r²−μχ V'/r`; infimum của các mode là Φ_V. Vì mode n=0 cho 0, `Φ_V≤0`.
- Tính hữu hạn/liên tục: trên compact radial interval, λ_n tăng bậc hai trong n trong khi μχ bị chặn bởi 2γ; do đó inf đạt trong hữu hạn mode cục bộ. Cần nêu compact-local finite minimum, không phải một số mode hữu hạn đồng nhất trên toàn interval nếu V'/V không bị chặn toàn cục.
- `Φ_V≡0 iff rV'≤αcrit V`: đúng nếu inf angular coefficient đạt tại mode; chiều đảo dùng degree-1 maximizing mode.
- Novelty: mở rộng điều kiện V'≤0 của Nguyen–Nguyen–Pham (2025) thành điều kiện tăng có ngưỡng phổ. Tuy nhiên đây là corollary của Proposition 1, Proposition 2 và Main Theorem 1, không phải kết quả độc lập.
- Đánh giá: **plausible and useful extension; novelty moderate**.

### 6.7. Corollary 2 — Exact power constants and shell extremizers

- Hằng số mode:
  `C_{n,χ}(α)=((d_k−2+α)²/4)+λ_n−αμχ`.
  Hoàn thành bình phương cho thấy biểu thức thứ hai trong pack; cần chứng minh `n+d_k−2−μχ≥0` để kết luận từng mode không âm. Đây là một hệ quả phổ cần phát biểu thành lemma, không nên lướt qua.
- Whole punctured space: logarithmic radial transform đưa bài toán về 1D trên toàn trục, infimum là `C_Dunkl(α)` nhưng không đạt vì profile tối ưu là hằng theo biến log và không thuộc L². Trường hợp C=0 vẫn cần phân tích riêng zero modes.
- N=1: hai giá trị α làm C=0 là hợp lý. Cần phân biệt mode radial constant và odd Dunkl-harmonic formal mode `|x|^{-2k}sgn(x)`; cả hai đều có logarithmic divergence ở một hoặc cả hai đầu theo weighted target norm.
- Shell: biến đổi log đưa interval độ dài `ln(r₂/r₁)` và Dirichlet Poincaré cho `π²/ln²(r₂/r₁)`. Extremizer sin(log r) nhân radial power và spherical mode minimizer là đúng dạng.
- **Cần kiểm tra kỹ cụm “strictly positive radial”**: Y constant có thể chọn dấu dương; nhưng extremizer chỉ unique up to scaling nếu `P₀` đúng một chiều, điều này đúng. Với N=1 và d_k>1, radial mode cũng một chiều.
- **Cần kiểm tra “sign-changing” cho mọi mode có μχ>0:** một h-harmonic có μχ>0 trực giao với constants trên sphere nên nếu thực-valued không đồng nhất 0 thì phải đổi dấu; với complex-valued, “sign-changing” không phải thuật ngữ đúng — nên phát biểu “not of one sign” chỉ sau khi giới hạn real-valued extremizers hoặc dùng orthogonality.
- Đánh giá: **strong if spectral positivity and domain statements are rigorous**.

### 6.8. Example 1 — Z₂^N mode-crossing cascade

- Parity character S có minimal degree |S|, được đại diện bởi square-free monomial `∏_{j∈S}x_j`; với multiplicity k_j, μ_S=2Σ_{j∈S}k_j. Chọn top m weights để tối thiểu hóa mode constant là hợp lý.
- Giao điểm giữa degree m−1 và m có dạng `(d_k+2m−3)/(2k_m)`; công thức được suy ra từ hiệu λ_m−λ_{m−1}=d_k+2m−3 và hiệu μ=2k_m.
- Cần kiểm tra wording “whenever consecutive multiplicities coincide”: bằng nhau của k_m và k_{m+1} không làm hai ngưỡng α_m và α_{m+1} trùng nhau vì tử số khác nhau. Nó tạo degeneracy giữa các subsets cùng degree, không tự động tạo simultaneous crossings ở hai degree liên tiếp. Nên viết rõ “within-degree multiplicity of minimizing subsets” thay vì dễ gây hiểu lầm là ngưỡng liên tiếp trùng.
- Đánh giá: **clean explicit example; incremental consequence of mode formula**.

## 7. Novelty verdict của dự án Dunkl

**Kết luận:** `PARTIALLY KNOWN`, nhưng bị hạ xuống `SUSPECTED FALSE` ở cấp toàn bộ theorem package vì Main Theorem 1(2) như đang phát biểu có phản ví dụ phổ.

- Không mới: Dunkl Bessel-pair Hardy, h-harmonic decomposition, radial ODE ground-state transform, weighted Hardy inequalities.
- Có thể mới: exact central-reflection spectral threshold, αcrit theo Coxeter type/reducible active subsystem; phân biệt αBD=1 và αcrit>1; exact shell extremizers/mode-crossing.
- Điều kiện để novelty đứng vững: sửa Main Theorem 1(2); chứng minh bound `μχ≤n||M_k||`; hoàn thiện extension lên H¹_{k,0}; kiểm tra all mode constants và N=1 edge cases.

---

# PHẦN III — TỔNG HỢP VÀ KẾ HOẠCH SỬA

## 8. Bảng ưu tiên theo mức độ nghiêm trọng

| Ưu tiên | Tài liệu / mệnh đề | Vấn đề | Hành động bắt buộc |
|---|---|---|---|
| P0 | Dunkl Main Theorem 1(2) | Có phản ví dụ từ radial ground-state threshold + angular defect âm | Rút bỏ hoặc bổ sung coercive slack; không giữ lượng từ “mọi W≥0” |
| P0 | Rotar Theorem k2 bilinear | Kết quả lõi, proof không nằm trong pack; variance-sum condition có thể lệch giữa lemma và proof | Đưa proof đầy đủ, kiểm tra θ₁+θ₂ và constant dependency |
| P1 | Rotar W₁ sharp theorem | Rearrangement, finite differences, lower bounds và zero-log constants | Audit từng estimate và cung cấp construction lower-bound tường minh |
| P1 | Rotar Kolmogorov recursion | Nhiều bước smoothing, signed measure và tối ưu h | Viết lemma recursion độc lập; chứng minh không mất log |
| P1 | Dunkl Proposition 2(2) | Bound μχ≤n||M_k|| là then chốt nhưng không hiển nhiên | Tách thành theorem representation-theoretic, chứng minh đầy đủ |
| P1 | Dunkl Proposition 1(3) | Extension từ smooth/Lip sang H¹_{k,0} chưa được bảo đảm | Chứng minh control của ∇u và jump seminorm |
| P2 | Rotar subadditivity/block lift | Transfer chỉ có trong 3 regime | Giữ rõ open problem ngoài các regime; không quảng bá quá mức |
| P2 | Lean pack | Chỉ formalize auxiliary real-variable lemmas | Mô tả đúng scope; không gọi là formal proof của paper |
| P2 | Dunkl Z₂^N cascade | Wording degeneracy chưa chính xác | Sửa mô tả equal multiplicities và crossing |

## 9. Kế hoạch sửa theo thứ tự

### Giai đoạn A — Chặn lỗi sai

1. Tạm bỏ Main Theorem 1(2) trong Dunkl pack. Dựng phản ví dụ hoàn chỉnh trên shell với V cụ thể, mode degree 1 và W bằng first radial eigenvalue.
2. Kiểm tra rank-one A₁ cho jump identity, BD threshold và dấu của V' bằng tính trực tiếp.
3. Chạy numerical/symbolic check cho các công thức αcrit ở A, B, D, I₂, Z₂^N; đây chỉ là sanity check, không thay chứng minh.

### Giai đoạn B — Đóng proof gaps

1. Rotar: proof `R₂` geometric mean, `R₃` L¹ estimate, proper-subset terms, lattice no-go và subadditivity.
2. Dunkl: proof spectral estimate μχ; proof extension to H¹_{k,0}; proof necessity trong BD/Markov characterization.
3. Với mọi theorem: ghi rõ signed vs probability measure, domain, support, boundary conditions, real vs complex functions và constant dependencies.

### Giai đoạn C — Chuẩn hóa claim novelty

- Rotar: nói “sharp block-level exponents under finite second moments” và nhấn mạnh transfer chỉ ở ba regimes; không gợi ý universal summand-level lift.
- Dunkl: định vị là “spectral threshold refinement and symmetry-breaking/Markovianity separation beyond the 2025 Bessel-pair theorem”, không nói là giới thiệu Bessel-pair method trong Dunkl theory.
- Lean: ghi chính xác những auxiliary lemmas đã formalize, đồng thời nêu rõ main probabilistic theorems chưa formalized.

## 10. Kết luận cuối cùng

Hai dự án có tiềm năng nhưng ở trạng thái rất khác nhau:

- **Rotar–k-block:** không thấy một mâu thuẫn hiển nhiên trong headline statements từ các pack; các số mũ và cấu trúc proof có logic nội tại. Tuy nhiên, các định lý có độ khó kỹ thuật cao và pack Lean chưa kiểm chứng phần quyết định. Kết luận hiện tại là **đáng đầu tư proof audit**, chưa đủ cơ sở để kết luận đã đạt chuẩn top journal.
- **Dunkl–Hardy:** phần spectral threshold và mode crossing có thể tạo đóng góp mới đáng kể, nhưng Main Theorem 1(2) hiện có dấu hiệu sai mạnh. Phải sửa lỗi này trước mọi đánh giá tích cực về toàn bộ manuscript. Prior art 2025 cũng buộc tác giả phải thu hẹp novelty claim.

**Khuyến nghị tổng thể:** không gửi bản Dunkl với Main Theorem 1(2) hiện tại. Với Rotar, ưu tiên một vòng proof audit độc lập cho ba kết quả quyết định: W₁ phase transition, unconditional bilinear R₂ bound và Kolmogorov recursion. Chỉ sau khi các proof này đứng vững mới nên đầu tư vào polishing, bibliography và journal targeting.

---

## Tài liệu tham khảo và nguồn kiểm tra ngoài

1. S. S. Vallender, “Calculation of the Wasserstein Distance Between Probability Distributions on the Line”, *Theory of Probability and its Applications* 18 (1974), 784–786. DOI: https://doi.org/10.1137/1118101
2. L. Mattner, “A convolution inequality, yielding a sharper Berry–Esseen theorem for summands Zolotarev-close to normal”, *Theory of Probability and Mathematical Statistics* 111 (2024), 45–122. DOI: https://doi.org/10.1090/tpms/1217
3. D. T. Nguyen, P. V. Nguyen, H. T. T. Pham, “Hardy inequalities with Bessel pair for Dunkl operator”, *Advanced Nonlinear Studies* 25(4) (2025), 1127–1141. DOI: https://doi.org/10.1515/ans-2023-0198
4. J. Lyu, Y. Jin, S. Shen, L. Tang, “Weighted Hardy–Rellich Inequality for Dunkl Operators”, *Mathematics* 11(6) (2023), 1487. DOI: https://doi.org/10.3390/math11061487

*Ghi chú nguồn:* Các kết luận về nội dung pack được rút trực tiếp từ bốn tài liệu được cung cấp. Các tài liệu ngoài chỉ được dùng để kiểm tra prior art và định vị novelty; chúng không thay thế việc kiểm tra proof gốc.
