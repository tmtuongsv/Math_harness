# Brainstorm Log: Mesh-Free Doubly Stochastic Feynman-Kac Solvers for Reflected Darcy Transport: Weak Convergence and Boundary Error Bounds

- **Idea Slug:** `2026-meshfree-feynman-kac-darcy-uq`
- **Started:** `2026-12-13`

> Record each brainstorming round, the reasoning/creative frameworks applied, key disagreements between agent roles, Python toy experiments, dead ends, and user steering decisions.

---

## Round 1 — Divergent Expansion & Literature Grounding

- **Frameworks applied:** (e.g., Mathematical SCAMPER, Analogical Transfer, First-Principles Audit)
- **Ideator proposals:**
  1. ...
  2. ...
  3. ...
- **Literature Scout findings (verified arXiv/OpenAlex):**
  - ...
- **User checkpoint decision:**
  - Selected direction(s): ...
  - Pruned / merged notes: ...

---

## Round 2 — Dialectical Stress-Test & Toy Verification

- **Skeptic (Counterexamples & Abductive Diagnosis):**
  - Scripts run (`experiments/`): ...
  - Breakage points / counterexamples found: ...
  - Abductive fix (minimal condition suggested): ...
- **Proof Architect (Lemma Skeleton & Bottlenecks):**
  - Proposed proof strategy: ...
  - Hardest technical bottleneck: ...
  - Estimated Lean 4 tier: ...
- **User checkpoint decision:**
  - ...

---

## Dead Ends & Lessons Learned (Do Not Repeat)

- ...

## Round 1 — Mở rộng hướng nghiên cứu & Tra cứu tài liệu

### Tóm tắt Literature Scout
- **Cliffe, Giles, Scheichl & Teckentrup (2011):** MLMC-FEM cho Darcy ngẫu nhiên (log-normal KL), dùng lưới FEM chứ không dùng Feynman--Kac không lưới.
- **Sawhney et al. (2023) / Miller et al. (2024) (*Walk on Stars*):** Monte Carlo không lưới cho biên Neumann/Robin, nhưng cho PDE tất định hệ số trơn/hằng, chưa có KL ngẫu nhiên hay đối lưu Darcy.
- **Bossy, Gobet & Talay (2004):** Chứng minh hội tụ yếu $\mathcal{O}(h)$ cho sơ đồ Euler đối xứng của khuếch tán phản xạ (Neumann BC).
- **Khoảng trống cho CAMWA:** Chưa có công trình kết hợp **KL ngẫu nhiên + Feynman--Kac phản xạ (hoặc MLMC) + chuẩn đối chiếu thời gian địa phương 2 đầu $[0,L]$ + so sánh định lượng với FEM/FDM**.

### 4 hướng đề xuất từ Ideator
1. **Hướng 1 (Coupled Doubly Stochastic MLMC):** Ghép mức $(K_\ell, h_\ell, \Delta s_\ell)$ trong MLMC để giảm độ phức tạp từ $\mathcal{O}(\varepsilon^{-3}\text{--}\varepsilon^{-4})$ xuống $\mathcal{O}(\varepsilon^{-2}(\log\varepsilon)^2)$, xử lý đuôi log-normal của hằng số Lipschitz bằng rare-event splitting hoặc bước thời gian thích nghi. *(Độ khó: Trung bình–Cao)*
2. **Hướng 2 (Boundary Local-Time Bounds & Mixed $\Gamma_D \cup \Gamma_N$ $\mathcal{O}(\Delta s)$):** Chặn phi tiệm cận sai số thời gian địa phương $\Delta_{\mathrm{LT}}$ trên $[0,L]$ theo số Péclet $\mathrm{Pe}(\omega)$ + chuỗi Sturm--Liouville chính xác, và ghép phản xạ gương trên $\Gamma_N$ với bắt điểm thoát cầu Brownian trên $\Gamma_D$ để giữ hội tụ yếu $\mathcal{O}(\Delta s)$. *(Độ khó: Trung bình — chắc chắn nhất)*
3. **Hướng 3 (Truly Mesh-Free RBF/Spectral + Bismut--Elworthy--Li Sensitivities):** Thay lưới FD bằng RBF/Chebyshev $C^\infty$ cho vận tốc Darcy và tính trực tiếp gradient vùng thu giữ $\nabla_{\bx} u$. *(Độ khó: Trung bình–Cao)*
4. **Hướng 4 (Markovian-Lifted Reflected Anomalous Transport, $H \neq 1/2$):** Nâng nhân nhớ phân thứ bằng tổng $J$ hàm mũ thành PDE suy biến $(d+dJ)$ chiều (nơi FEM bất lực vì lời nguyền số chiều), giảm chi phí từ $\mathcal{O}(N^3)$ xuống $\mathcal{O}(N\log N)$. *(Độ khó: Cao)*

## Round 2 — Stress-test & Kiến trúc chứng minh (Hướng 2 + Hướng 4)

### Các điểm gãy được Skeptic phát hiện (và cách siết giả thiết)
1. **Hướng 2A (Chặn $\Delta_{\mathrm{LT}}$ trên $[0,L]$):**
   - Tại lớp biên $x \to 0$, $\Delta_{\mathrm{LT}}$ chỉ suy giảm theo $\mathcal{O}(\mathrm{Pe}^{-1} e^{-2k(T-t)})$ (không phải $e^{-\mathrm{Pe}}$); dưới KL log-normal, kỳ vọng $\mathbb{E}_\omega[\Delta_{\mathrm{LT}}]$ suy giảm dưới-mũ $\exp(-c(\log\mathrm{Pe}_0)^2/\sigma_Y^2)$.
   - *Cách xử lý:* Tách riêng chặn trong miền ($x \ge \delta L$) và chặn lớp biên ($x \to 0$).
2. **Hướng 2B (Biên hỗn hợp $\Gamma_D \cup \Gamma_N$):**
   - Tại góc giao $\overline{\Gamma_D}\cap\overline{\Gamma_N}$, nghiệm PDE mất tính trơn $C^4$ (kỳ dị $\log r$ hoặc $r^{\nu_1}$).
   - *Cách xử lý:* Giả sử $\overline{\Gamma_D}\cap\overline{\Gamma_N} = \emptyset$ (hoặc nêu rõ tốc độ hội tụ giảm tại góc).
3. **Hướng 4 (Nâng Markov $H \in (1/2, 1)$):**
   - Nếu $\sigma_0 = 0$, phương trình $\bx$ trở thành hyperbolic bậc nhất, điều kiện Neumann trên toàn biên $\partial D$ bị sai.
   - *Cách xử lý:* Bắt buộc $\sigma_0 > 0$, chọn nhất quán chuẩn fBM (Type-II RL với $\mathbf{Z}_0 = \mathbf{0}$), các $\gamma_j$ phân biệt, và định vị lợi thế là phá lời nguyền số chiều $\mathcal{O}(N_{\mathrm{grid}}^{d+dJ})$ của FEM + giảm bộ nhớ xuống $\mathcal{O}(J)$.

### Kiến trúc chứng minh & Lean 4 (Proof Architect)
- **Phần A (Hướng 2):** `lem:half-line-fk` + `lem:exit-coupling` + `lem:peclet-exit-prob` $\to$ `thm:peclet-lt-decay`; `lem:mixed-bc-sde-wp` $\to$ `thm:mixed-fk-duality` $\to$ `thm:weak-conv-mixed`.
- **Phần B (Hướng 4):** `lem:soe-l2-error` + `lem:volterra-l2-diff` + `lem:skorokhod-lip` (đa diện lồi) $\to$ `thm:volterra-skorokhod-stability`; `lem:markov-lift` $\to$ `thm:high-dim-fk-pde`.
- **Lean 4:** Tier 2 cho `lem:peclet-exit-prob`, `lem:soe-l2-error`, `lem:volterra-l2-diff`; Tier 3 cho đồng nhất thức Duhamel/SOE và đại số Péclet.
