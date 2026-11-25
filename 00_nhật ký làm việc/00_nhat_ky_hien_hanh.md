# Nhật ký Làm việc Dự án (Phiên Hiện Hành)

Tệp này tự động lưu vết 5–7 phiên làm việc gần nhất để tối ưu hóa bộ nhớ ngữ cảnh.  
*Tác giả cấu hình:* T.M.Tường & Antigravity

---

## [2026-11-25 23:29] Hoàn tất tài liệu hướng dẫn vận hành Harness

- **Môi trường:** Linux (`/mnt/data` `exfat` cho workspace `Math/`, `/home/tmt` `ext4` cho `~/.venv` và `~/lean_workspace`) — Nhánh Git `master`
- **Tệp liên quan:** [HUONG_DAN_VAN_HANH.md](file:///home/tmt/data/Harness/Math/HUONG_DAN_VAN_HANH.md), [SPEC.md](file:///home/tmt/data/Harness/Math/SPEC.md), [AGENTS.md](file:///home/tmt/data/Harness/Math/AGENTS.md)
- **Mục tiêu phiên:** Lưu nhật ký cập nhật và biên soạn tài liệu hướng dẫn giải thích kiến trúc cùng quy trình vận hành thực tế của harness.
- **Nội dung đã hoàn thành:** Tạo [HUONG_DAN_VAN_HANH.md](file:///home/tmt/data/Harness/Math/HUONG_DAN_VAN_HANH.md) tổng hợp kiến trúc 2 vùng (`exfat`/`ext4`), giải thích 6 skills và 3 hooks, quy trình 6 bước cho một bài báo mới, bảng lệnh tra cứu nhanh và lưu ý bảo trì.
- **Tồn đọng & Bước tiếp theo:** Sẵn sàng mở bài báo nghiên cứu thực tế đầu tiên hoặc dọn bài mẫu `2026-smoke-test` khi người dùng yêu cầu.

## [2026-11-25 23:23] Hoàn tất triển khai Math Research Harness (Pha 1–4)

- **Môi trường:** Linux (`/mnt/data` `exfat` cho mã nguồn/bản thảo, `/home/tmt` `ext4` cho `~/.venv` và `~/lean_workspace`) — Nhánh Git `master`
- **Tệp liên quan:** [SPEC.md](file:///home/tmt/data/Harness/Math/SPEC.md), [AGENTS.md](file:///home/tmt/data/Harness/Math/AGENTS.md), [hooks.json](file:///home/tmt/data/Harness/Math/.agents/hooks.json)
- **Mục tiêu phiên:** Thiết kế và triển khai hoàn chỉnh harness nghiên cứu Lý thuyết xác suất thuần túy.
- **Nội dung đã hoàn thành:**
  - Hoàn tất Pha 1: cài `leanprover/lean4:v4.36.0`, gỡ 2 bản cũ (`v4.29.1`, `v4.30.0-rc2`), cài `uv 0.13.10` và các thư viện Python (`sympy`, `mpmath`, `numpy`, `scipy`, `matplotlib`) vào `~/.venv`.
  - Hoàn tất Pha 2: khởi tạo Git, `AGENTS.md`, `~/lean_workspace/` với `mathlib4` tag `v4.36.0` (tải đủ 9.117 tệp cache `.olean`), tạo `shared/scripts/` và `shared/templates/paper_template/`.
  - Hoàn tất Pha 3: cài 6 skills (`paper-bootstrap`, `lit-radar-bibtex`, `proof-discovery-audit`, `lean-3tier-verifier`, `latex-paper-authoring`, `adversarial-referee`) và 3 lifecycle hooks (`PreToolUse`, `PostToolUse`, `Stop`).
  - Hoàn tất Pha 4: chạy smoke test thành công trên `papers/2026-smoke-test/` (Python SymPy/NumPy, R `ggplot2`, Lean 4 Cấp 1 + Cấp 2 với `#print axioms`, biên dịch PDF LaTeX 0 lỗi, kiểm chứng cả 3 hooks).
- **Tồn đọng & Bước tiếp theo:** Sẵn sàng khởi tạo bài báo nghiên cứu thực tế đầu tiên bằng `new_paper.py` (hoặc xóa `papers/2026-smoke-test` và `~/lean_workspace/Papers/Y2026SmokeTest*` nếu muốn dọn mẫu thử).
