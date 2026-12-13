# Referee Notes (Giai đoạn 6)

- **Phân công mô hình / agent (`adversarial-referee`):**
  - Referee A (Proof Rigor): `research` subagent, `Model: "pro"`
  - Referee B (Assumptions & Counterexamples): `research` subagent, `Model: "inherit"`
  - Referee C (Notation & Citations): `research` subagent, `Model: "flash"`
  - Editor (Novelty, Significance & Positioning): `research` subagent, `Model: "pro"`
  - Blind Proof Reconstruction (`prop:darcy_1d_exact`): `research` subagent, `Model: "inherit"`
- **Thời gian & công sức ước lượng:** ~4–5 phút (5 subagent chạy song song; tổng hợp báo cáo ~1 phút).
- **Độ trơn tru:** Skill `adversarial-referee` chạy rất trơn tru; cả 5 subagent hoàn thành độc lập và phát hiện chính xác lỗi toán học cốt lõi (`prop:darcy_1d_exact` sai tại $x=0$), mâu thuẫn điều kiện biên $\Gamma_D/\Gamma_N$, và các lỗi thiếu chặt chẽ xác suất.
