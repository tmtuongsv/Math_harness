# PHẢN BIỆN ADVERSARIAL REVIEW
## External Adversarial Review Pack — Research Blueprint (Step 0)

**Phạm vi:** Phản biện blueprint về sharp \(k\)-block phase transitions, truncated Rotar functional, convolution inequalities và subadditivity.

**Kết luận sơ bộ:** **REVISE BLUEPRINT FIRST** — chưa nên chuyển sang viết manuscript hoặc formalize toàn bộ bằng Lean 4.

> Lưu ý: Đây là phản biện toán học trên nội dung blueprint và proof sketches được cung cấp. Các nhận định về novelty/literature là đối chiếu sơ bộ, chưa thay thế systematic literature review đầy đủ đến tháng 12/2026. “FATAL” dưới đây chỉ lỗi làm hỏng bước chứng minh hiện tại, không mặc nhiên có nghĩa định lý tương ứng sai.

---

## 1. Tóm tắt đánh giá

Blueprint đề xuất ba hướng chính:

1. **Theorem 1 — Wasserstein \(W_1\):** chuyển pha số mũ theo số block \(k\), với hiện tượng bão hòa tuyến tính tại \(k=3\).
2. **Theorem 2 — Kolmogorov distance:** bilinear inequality cho \(k=2\), kết quả exponent \(5/8\) cho \(k=4\), và lattice no-go.
3. **Theorem 3 — Subadditivity:** các kết quả subadditivity cho truncated Rotar functional, multi-summand block lift và cận dưới cho hằng số \(C_0\).

Nhận định tổng quát:

- Theorem 1 có ý tưởng đáng theo đuổi, đặc biệt là phương pháp rearrangement.
- Theorem 2a có vấn đề trong cách phân hoạch các khoảng âm gần gốc tọa độ; một cận trọng số được sử dụng không đúng trên toàn miền tích phân.
- Theorem 2b có cấu trúc smoothing hợp lý, nhưng cần hoàn thiện các bước tích chập, đạo hàm theo nghĩa phân phối và smoothing error.
- Theorem 3 có khoảng trống nghiêm trọng trong bước truncation/Bikelis: phương sai sau truncation có thể bằng 0, khiến phép chuẩn hóa được viết trong proof sketch không xác định.
- Novelty chưa được thiết lập đủ chặt so với Mattner và các hướng cổ điển về Zolotarev metrics, pseudomoments và Berry–Esseen bounds.

---

## 2. Theorem 1 — Sharp \(W_1\) phase transition

### 2.1. Lemma `W_lower_bound`

Mệnh đề cần chứng minh:

\[
|W(u)-W(v)|\geq \frac16|u-v|\max\{w(u),w(v)\}.
\]

Đây là lemma nền tảng vì nó liên kết độ lệch lượng tử \(|U_b-V_b|\) với truncated Rotar functional.

**Đánh giá:** Chưa có phản ví dụ trực tiếp đối với hằng số \(1/6\), nhưng proof sketch chưa chứng minh đầy đủ trường hợp tổng quát. Cần tách ít nhất các trường hợp:

- \(u,v\) cùng thuộc \([-1,1]\);
- \(u,v\) cùng nằm ngoài \([-1,1]\);
- \(u,v\) trái dấu;
- đoạn nối \(u,v\) cắt qua \(-1\), \(1\), hoặc cả hai.

Đặc biệt cần xử lý khi một điểm gần 0 còn điểm kia có trị tuyệt đối lớn. Không nên chỉ dựa vào tính lẻ và tính tăng của \(W\) để kết luận bất đẳng thức.

**Phân loại: MAJOR — thiếu chứng minh lemma nền tảng.**

**Hướng sửa:** Chứng minh độc lập bằng phân tích từng miền của \(w\), sau đó formalize lemma trong Lean 4.

### 2.2. Reverse Hardy–Littlewood rearrangement

Từ mật độ của \(V_b\) bị chặn bởi \(L_b\), blueprint dùng:

\[
\mathbb P(w(V_b)\leq s)
\leq 2L_b\sqrt{s},\qquad 0\leq s\leq1,
\]

và suy ra:

\[
B_{b,*}(u)\geq
\min\left\{\frac{1}{4L_b^2},1\right\}u^2.
\]

Công thức có cơ sở toán học. Trường hợp \(u\) gần 1 không tự động tạo phản ví dụ, nhưng cần trình bày rõ phân vị khi ngưỡng \(w(V_b)=1\) được vượt qua.

Đẳng thức layer-cake:

\[
\int_0^\infty p_b(t)^k\,dt
=
k\int_0^1u^{k-1}f_b(u)\,du
\]

phù hợp với công thức tích phân lớp cho rearrangement giảm \(f_b\).

**Điểm cần làm rõ:** Định nghĩa chính xác hai rearrangement trên cùng không gian xác suất chuẩn hóa; nêu điều kiện tích phân để áp dụng bất đẳng thức rearrangement; giải thích trường hợp các đại lượng có thể nhận giá trị vô hạn.

### 2.3. Trường hợp \(k=2\)

Đặt:

\[
M_b=\int_0^1f_b(u)\,du,\qquad
N_b=\int_0^1u^2f_b(u)\,du.
\]

Ta có:

\[
\int_0^1uf_b(u)\,du
\leq \sqrt{M_bN_b}.
\]

Nếu có các cận:

\[
M_b=O(\kappa_b^{1/2}),\qquad
N_b=O(\kappa_b),
\]

thì:

\[
\int_0^\infty p_b(t)^2dt
=2\int_0^1uf_b(u)\,du
=O(\kappa_b^{3/4}).
\]

Suy ra cấu trúc số mũ:

\[
\|F_{R_2}\|_1
=O((\kappa_1\kappa_2)^{3/8}).
\]

Phép suy luận số mũ hợp lý. Tuy nhiên, cận

\[
M_b\lesssim L_b^{1/2}\kappa_b^{1/2}
\]

phải được chứng minh hoặc dẫn đến một lemma cụ thể; không nên xem đây là hệ quả hiển nhiên của bước rearrangement trước đó.

### 2.4. Trường hợp \(k=3\) và early saturation

Nếu chứng minh được:

\[
\|F_{R_3}\|_1
\leq C(c_0)\prod_{b=1}^3\kappa_b^{1/3},
\]

thì bất đẳng thức trung bình nhân cho:

\[
\prod_{b=1}^3\kappa_b^{1/3}
\leq \frac{\kappa_1+\kappa_2+\kappa_3}{3},
\]

tạo ra cận tuyến tính theo tổng \(\kappa_b\).

Đây là điểm có tiềm năng nghiên cứu đáng kể. Tuy nhiên, lower bound trên một họ ví dụ chỉ xác lập sharpness của exponent nếu chứng minh đầy đủ quan hệ tiệm cận giữa \(W_1\) và \(\tilde\kappa\). Cần đưa ra phép tính chi tiết cho họ \(Y_r^{\otimes k}\), không chỉ nêu kết quả \(\Theta(r^{k+1})\).

---

## 3. Theorem 2a — Zero-log uniform tiling

### 3.1. Bất đẳng thức phân rã ban đầu

Blueprint dùng:

\[
|F_{R_2}(x)|
\leq
\int_{\mathbb R}|D_1(u)|\,dP_2(x-u)
+L_2W_1(P_1,Q_1).
\]

Cách phân rã có thể biện minh bằng cách tách phần tích phân theo \(P_2\) và \(Q_2\), rồi sử dụng mật độ bị chặn của Gaussian. Chưa thấy lỗi cấu trúc trực tiếp ở bước này.

### 3.2. Vấn đề trong các khoảng âm gần gốc

Blueprint đặt:

\[
I_l=[l\delta_*,(l+1)\delta_*]
\]

và:

\[
A_l=\int_{I_{l-1}\cup I_l\cup I_{l+1}}|D_1(u)|\,du.
\]

Sau đó sử dụng cận:

\[
w(u)\geq ((|l|-1)\delta_*)^2
\]

trên toàn miền tích phân tạo nên \(A_l\).

**Cận này không đúng với cách đánh chỉ số hiện tại.**

Ví dụ \(l=-2\):

\[
I_{-3}\cup I_{-2}\cup I_{-1}
=[-3\delta_*,0].
\]

Trên miền này, \(w(u)\) có thể tiến về 0 khi \(u\to0\), trong khi cận được khẳng định là:

\[
w(u)\geq\delta_*^2.
\]

Vì vậy, bước chuyển từ \(A_l\) sang \(\kappa_1\) không được bảo đảm trên toàn bộ miền tích phân. Điều này ảnh hưởng trực tiếp đến cận tổng:

\[
\sum_l\sqrt{L_1(l)A_l}
\leq
\frac{\pi\sqrt{L_1\kappa_1}}{\delta_*}.
\]

**Phân loại: MAJOR — lỗi trong proof sketch.**

Điều này chưa chứng minh Theorem 2a sai, nhưng chứng minh hiện tại chưa đủ.

**Hướng sửa:**

- Tách riêng miền dương và miền âm.
- Xử lý các khoảng gần 0 bằng một ước lượng core thích hợp.
- Xem xét các khoảng lân cận một phía khi sử dụng tính chất \(D_1'\geq-q_1\).
- Chứng minh lại tính hữu hạn lần phủ của các miền tích phân khi cộng theo \(l\).
- Sau khi sửa, tính lại toàn bộ hằng số và phụ thuộc vào \(\delta_*\).

### 3.3. Trường hợp bất đối xứng \(\kappa_1\ll\kappa_2\)

Với \(\kappa_1\leq\kappa_2\), phép chuyển:

\[
\kappa_1^{1/2}
\leq(\kappa_1\kappa_2)^{1/4}
\]

là đúng. Vì vậy:

\[
L_2L_1^{1/2}\kappa_1^{1/2}
\leq
L_2L_1^{1/2}(\kappa_1\kappa_2)^{1/4}.
\]

Tuy nhiên, riêng phép chuyển số mũ này không đủ chứng minh bilinear inequality. Cần kiểm tra đồng đều các hằng số khi:

\[
\kappa_1\to0,\quad \kappa_2\not\to0
\]

và trường hợp ngược lại, đặc biệt trong bước chọn \(\delta_*\).

---

## 4. Theorem 2b — Kolmogorov exponent \(5/8\)

Blueprint dùng:

\[
\|F_{R_4}*\gamma_h\|_\infty
\leq
\|F_{R_3}\|_{L^1}
\|D_4*\gamma_h'\|_\infty.
\]

Với Gaussian kernel có độ lệch chuẩn \(h\):

\[
\|D_4*\gamma_h'\|_\infty
\leq
\|D_4\|_\infty\|\gamma_h'\|_1
=
\sqrt{\frac2\pi}\frac{\|D_4\|_\infty}{h}.
\]

Cận Gaussian này đúng theo chuẩn \(L^1\) của đạo hàm mật độ Gaussian.

Nếu:

\[
\|F_{R_3}\|_1\leq C\tilde\kappa,\qquad
\|D_4\|_\infty\leq C\kappa_4^{1/4},
\]

thì:

\[
\|F_{R_4}*\gamma_h\|_\infty
\leq C\frac{\tilde\kappa^{5/4}}{h}.
\]

Cân bằng với sai số smoothing \(Ch\) bằng cách chọn:

\[
h=\tilde\kappa^{5/8}
\]

cho exponent \(5/8\).

### Các điểm cần hoàn thiện

1. **Tích chập và đạo hàm:** Phải chứng minh đẳng thức trong nghĩa phân phối hoặc Stieltjes vì \(P_4\) có thể là phân phối nguyên tử. Không được giả định CDF khả vi cổ điển.
2. **Smoothing error:** Phải phát biểu chính xác lemma:
   \[
   \Delta(F,\Phi)
   \leq\|(F-\Phi)*\gamma_h\|_\infty+Ch,
   \]
   nêu rõ \(h\) là độ lệch chuẩn hay phương sai và các điều kiện áp dụng cho CDF có bước nhảy.
3. **Proper subsets:** Cần chứng minh các hạng tử proper subsets đều là \(O(\tilde\kappa)\) với hằng số đồng đều theo các block và \(m\).

**Phân loại: MAJOR — ý tưởng có tiềm năng nhưng proof chưa hoàn chỉnh.**

Chưa có cơ sở để tuyên bố exponent \(5/8\) là tối ưu. Blueprint cũng thừa nhận các exponent \(3/4\) và \(1\) vẫn còn mở ở những trường hợp tương ứng.

---

## 5. Theorem 3 — Subadditivity

### 5.1. Gaussian contraction

Blueprint viết:

\[
(D_1*q_2)(x)
=
\int D_1(y)
[q_2(x-y)-q_2(x)+yq_2'(x)]\,dy.
\]

Việc loại bỏ hai số hạng dựa vào:

\[
\int D_1(y)\,dy=0,\qquad
\int yD_1(y)\,dy=0.
\]

Với hai phân phối có cùng moment bậc nhất và bậc hai, các đẳng thức này có cơ sở. Tuy nhiên, proof sketch chưa giải thích đầy đủ điều kiện tích phân tuyệt đối để sử dụng phép biến đổi.

Khi \(\theta_2\) rất nhỏ, phải chứng minh hằng số contraction thực sự độc lập với \(\theta_2\). Cần chứng minh riêng hai miền:

\[
|y|\leq\sqrt{\theta_2},
\qquad
|y|>\sqrt{\theta_2}.
\]

**Đánh giá:** Chưa có phản ví dụ trực tiếp đối với lemma, nhưng chứng minh còn thiếu các kiểm soát tích phân và tính đồng đều.

### 5.2. Lemma `R2_kappa1`

Cận dự kiến:

\[
\int w(x)|F_{R_2}(x)|\,dx
\leq48(\kappa_1+\kappa_2).
\]

Ý tưởng dùng biểu diễn finite difference và kiểm soát trọng số trên các khoảng hỗ trợ là hợp lý. Tuy nhiên, cần chứng minh rõ quan hệ giữa \(x\), \(x_1+x_2\) và độ dài khoảng trong từng thành phần finite difference.

Không thể chỉ dùng:

\[
w(x_1+x_2)\leq2(w(x_1)+w(x_2))
\]

mà bỏ qua sự biến thiên của trọng số dọc theo khoảng tích phân.

### 5.3. Truncation và Bikelis (1966)

Blueprint đặt:

\[
\bar Y_j=Y_j\mathbf1_{\{|Y_j|\leq1\}}
\]

rồi dự kiến áp dụng non-uniform Berry–Esseen:

\[
\left|
F_{(\bar S-\bar\mu)/\bar\sigma}(u)-\Phi(u)
\right|
\leq
C(1+|u|)^{-3}
\sum_j\mathbb E|\bar Y_j|^3.
\]

Bước này chưa hợp lệ trong toàn bộ miền giả thiết.

#### Vấn đề A — Phương sai sau truncation có thể bằng 0

Xét:

\[
Y_j=
\begin{cases}
a_j,&\text{với xác suất }1/2,\\
-a_j,&\text{với xác suất }1/2,
\end{cases}
\qquad a_j>1.
\]

Khi đó:

\[
\bar Y_j=0
\]

gần như chắc chắn với mọi \(j\), nên:

\[
\bar\sigma=0.
\]

Không thể chuẩn hóa và áp dụng Berry–Esseen theo biểu thức đã viết.

Đây là phản ví dụ trực tiếp đối với tính hợp lệ của bước chứng minh hiện tại, không phải phản ví dụ đối với kết luận subadditivity.

**Phân loại: FATAL đối với proof hiện tại.**

#### Vấn đề B — Centering

Các biến sau truncation không nhất thiết có kỳ vọng bằng 0:

\[
\mathbb E[\bar Y_j]\neq0.
\]

Phải kiểm soát tổng:

\[
\sum_j\mathbb E[\bar Y_j]
\]

và sự thay đổi phương sai sau truncation.

#### Vấn đề C — Hệ số chuẩn hóa

Dạng non-uniform Berry–Esseen phải được áp dụng đúng với tổng phương sai của các biến đã center và chuẩn hóa. Không thể bỏ qua hệ số chuẩn hóa khi tổng phương sai sau truncation nhỏ.

**Hướng sửa:**

- Không mặc định truncation tại ngưỡng 1 là phù hợp trong mọi trường hợp.
- Có thể tách phần phương sai nằm trong \(|Y_j|\leq1\) và phần phương sai tập trung ở \(|Y_j|>1\).
- Xử lý phần thứ hai bằng một ước lượng trực tiếp thay vì cố chuẩn hóa tổng đã truncation.
- Hoặc dùng ngưỡng truncation thích nghi và chứng minh riêng trường hợp phương sai sau truncation suy biến.

### 5.4. Cận dưới hằng số \(C_0\)

Blueprint sử dụng:

\[
I=\int_0^\infty w(x)x\phi(x)\,dx
=
\int_0^1x^3\phi(x)\,dx+
\int_1^\infty x^2\phi(x)\,dx.
\]

Tính tích phân cho:

\[
I=2\phi(0)-2\phi(1)+\overline\Phi(1),
\]

và:

\[
1+2I\approx1.9452.
\]

Phần tính tích phân số học nhất quán. Tuy nhiên, kết luận:

\[
C_0\geq1.945197
\]

còn phụ thuộc vào phép xây dựng phân phối `SkewBern(q)` và khai triển tiệm cận, mà blueprint chưa định nghĩa đầy đủ.

Cần bổ sung:

1. Phân phối chính xác của \(X_2\).
2. Điều kiện mean-zero và variance-one.
3. Tính toán \(\kappa_1(Y_2,G_2)\).
4. Chứng minh phép lấy giới hạn \(q\to0\), sau đó \(\varepsilon\to0\).
5. Chứng minh các số hạng \(o(\varepsilon)\) đủ đồng đều để lấy tỷ số.

Nếu thiếu các bước này, \(1.945197\) mới là ứng viên cận dưới, chưa phải kết quả đã được chứng minh.

---

## 6. Novelty và đối chiếu tài liệu

### 6.1. Mattner (2024)

Công trình cần đối chiếu đặc biệt:

* A convolution inequality, yielding a sharper Berry–Esseen theorem for summands Zolotarev-close to normal.*

Đây là tài liệu quan trọng đối với Theorem 2. Blueprint không thể chỉ giới thiệu kết quả mới như một cải tiến chung của convolution inequality.

Cần làm rõ:

- Vì sao truncated Rotar functional tạo ra cấu trúc mạnh hơn \(W_1\)?
- Lợi thế khi \(\kappa_1\ll\kappa_2\) được định lượng ra sao?
- Bilinear geometric-mean bound có thực sự không suy ra được từ định lý cũ cộng với các bất đẳng thức bổ trợ hay không?
- Các giả thiết và hằng số có tương thích để so sánh trực tiếp không?

Việc tuyên bố geometric mean sắc hơn arithmetic mean chỉ có giá trị khi chứng minh được cải thiện thực sự, không chỉ là thay đổi cách trình bày.

### 6.2. Các hướng cổ điển cần rà soát

Cần đối chiếu bản gốc các công trình của:

- Zolotarev — metrics và phương pháp xấp xỉ phân phối.
- Senatov — pseudomoments và xấp xỉ chuẩn.
- Ul'yanov — các định lý Berry–Esseen cải tiến.
- Rotar — phương pháp moment và xấp xỉ chuẩn.

Ngoài ra cần kiểm tra đầy đủ Jonas–Mattner (2025) và các công trình 2025–2026 có liên quan. Chưa đủ bằng chứng thư mục trong lần rà soát này để khẳng định các kết quả đó đã hoặc chưa bao phủ các định lý của blueprint.

### 6.3. Đánh giá sơ bộ khả năng công bố

| Tạp chí | Đánh giá sơ bộ |
|---|---|
| EJP | Có tiềm năng nếu chứng minh hoàn chỉnh các định lý và tính sắc |
| Bernoulli | Đòi hỏi đóng góp lý thuyết rõ và khác biệt đáng kể |
| SPA | Phù hợp nếu phát triển thành lý thuyết xấp xỉ phân phối có chiều sâu |
| JTP | Có thể phù hợp nếu đóng góp tập trung vào các bất đẳng thức xác suất mới |

Không nên đánh giá chất lượng Q1 chỉ dựa vào exponent \(5/8\) hay hằng số \(1.9452\). Câu hỏi quyết định là: định lý mới giải quyết được vấn đề nào mà các công cụ hiện có không giải quyết được?

---

## 7. Các vấn đề thiết kế nghiên cứu cần bổ sung

### 7.1. Bảng so sánh định lượng với kết quả cũ

Nên xây dựng bảng có các cột:

- Bài toán và metric.
- Kết quả đã biết.
- Kết quả mới dự kiến.
- Giả thiết.
- Hằng số phụ thuộc vào tham số nào.
- Đóng góp thực sự so với tài liệu cũ.

Các kết quả cần đưa vào gồm \(W_1\) với \(k=2,3\), Kolmogorov với \(k=2,4\), subadditivity và lattice no-go.

### 7.2. Tính cần thiết của Assumption (A)

Giả thiết:

\[
\Theta_b\geq c_0>0
\]

được dùng để khống chế mật độ Gaussian. Cần trả lời:

- Có thể bỏ điều kiện này không?
- Nếu không, có phản ví dụ khi \(\Theta_b\to0\) không?
- Hằng số \(C(c_0)\) tăng theo tốc độ nào?
- Có thể thay bằng điều kiện yếu hơn liên quan trực tiếp đến mật độ không?

### 7.3. Lower bounds cần đa dạng hơn

Nên xây dựng và kiểm tra tối thiểu bốn họ:

1. Gaussian surgery.
2. Rademacher và lattice.
3. Phân phối lệch mạnh (skewed).
4. Heavy-tailed có moment bậc hai hữu hạn nhưng moment bậc ba vô hạn.

Đặc biệt phải kiểm tra trường hợp:

\[
\theta_{\min}\to0,
\]

vì đây là nơi các hằng số đồng đều có thể bị phá vỡ.

### 7.4. Phân biệt ba loại sharpness

Không nên dùng từ *sharp* chung chung:

- **Sharp exponent:** không thể cải thiện số mũ.
- **Sharp constant:** không thể giảm hằng số.
- **Uniform sharpness:** kết quả vẫn sắc đồng đều theo \(m\), các block và tỷ lệ phương sai.

Đây là ba tuyên bố khoa học khác nhau.

---

## 8. Danh sách vấn đề theo mức độ ưu tiên

### FATAL — phải giải quyết trước

1. Sửa lập luận truncation và Bikelis trong Theorem 3. Trường hợp phương sai sau truncation bằng 0 hiện chưa được xử lý.

### MAJOR — cần chứng minh hoặc rà soát lại

2. Chứng minh đầy đủ `lem:W_lower_bound`.
3. Sửa cách phân hoạch các khoảng âm trong Theorem 2a.
4. Chứng minh đồng đều các hằng số trong uniform tiling.
5. Hoàn thiện phép tích chập và Gaussian smoothing của Theorem 2b.
6. Chứng minh Gaussian contraction không phụ thuộc \(\theta_2\).
7. Hoàn thiện lower-bound construction cho \(C_0\).
8. Đối chiếu novelty với Mattner và các kết quả cổ điển.

### MINOR — hoàn thiện bản thảo

9. Chuẩn hóa notation giữa \(Y_j\), \(U_b\), \(S_m/B_m\).
10. Định nghĩa đầy đủ `SkewBern(q)`.
11. Nêu rõ điều kiện tích phân và tính khả vi theo nghĩa phân phối.
12. Tách các tuyên bố sharp exponent, sharp constant và uniform sharpness.

---

## 9. Phán quyết

# REVISE BLUEPRINT FIRST

Chưa nên chuyển sang viết manuscript.

Lý do:

- Có lỗi trong một bước ước lượng của Theorem 2a.
- Bước truncation của Theorem 3 chưa hợp lệ trong toàn bộ miền giả thiết.
- Theorem 2b có tiềm năng nhưng chưa hoàn chỉnh.
- Novelty chưa được xác lập đủ chặt so với Mattner (2024) và trường phái Zolotarev–Senatov–Ul'yanov.

Không kết luận ba định lý sai. Kết luận là blueprint hiện tại chưa đủ sức bảo vệ ba định lý trước một referee khó tính.

---

## 10. Chiến lược nghiên cứu đề xuất

Không nên cố viết cả ba theorem thành một bài báo ngay lập tức. Nên chia thành ba work package.

### WP1 — Sharp Wasserstein Phase Transition

**Ưu tiên cao nhất.**

- Tập trung Theorem 1.
- Chứng minh hoàn chỉnh rearrangement.
- Xây dựng lower bound.
- Làm rõ tại sao \(k=3\) là điểm bão hòa.
- Kiểm tra khả năng mở rộng sang các trọng số khác.

### WP2 — Kolmogorov Convolution Inequalities

- Sửa Theorem 2a.
- Hoàn thiện Theorem 2b.
- Chứng minh geometric-mean bilinear inequality.
- Đối chiếu trực tiếp với Mattner.
- Xây dựng phản ví dụ lattice.

### WP3 — Subadditivity

- Chứng minh Gaussian contraction.
- Thiết kế lại truncation.
- Xử lý trường hợp phương sai suy biến.
- Chứng minh ba regime multi-summand.
- Hoàn thiện cận dưới \(C_0\).

---

## 11. Chiến lược Lean 4

Không nên đưa toàn bộ blueprint vào Lean 4 ngay lúc này. Không nên formalize proof sketch chưa qua kiểm tra toán học.

Lean có thể xác nhận một chứng minh hình thức hợp lệ từ các giả thiết đã khai báo, nhưng không tự động xác nhận rằng các giả thiết ấy mô tả đúng bài toán xác suất ban đầu.

Thứ tự đề xuất:

1. Chứng minh toán học trên giấy.
2. Kiểm tra bằng phản ví dụ số và mô phỏng khi phù hợp.
3. Xây dựng bộ lemma độc lập.
4. Formalize từng lemma trong Lean 4.
5. Formalize các định lý chính.
6. Kiểm tra sự tương ứng giữa mô hình xác suất hình thức và giả thiết toán học của manuscript.

Ưu tiên formalize ba lemma:

- `W_lower_bound`.
- `deltak_support_L1`.
- `gauss_contraction`.

Đây là các mắt xích có khả năng tái sử dụng trong nhiều kết quả khác.

---

## 12. Kết luận cuối cùng

Blueprint có một ý tưởng nghiên cứu đáng theo đuổi, đặc biệt là hướng \(W_1\) early saturation tại \(k=3\). Tuy nhiên, giá trị hiện tại nằm ở tiềm năng của các định lý, chưa phải ở việc các định lý đã được chứng minh thành công.

Bước tiếp theo nên là một vòng **Adversarial Review Step 1**, tập trung vào:

1. Tìm phản ví dụ thực sự cho từng lemma.
2. Viết lại các chứng minh có lỗ hổng thành chứng minh hoàn chỉnh.
3. Xác định chính xác định lý nào còn đứng vững sau khi sửa.

Sau đó mới nên cập nhật blueprint để làm cơ sở cho manuscript và Lean 4.

---

*Ghi chú về nguồn: Phản biện này dựa trên nội dung blueprint được cung cấp và đánh giá toán học của các proof sketches. Phần rà soát tài liệu bên ngoài là sơ bộ, chưa phải systematic literature review đầy đủ đến tháng 12/2026.*
