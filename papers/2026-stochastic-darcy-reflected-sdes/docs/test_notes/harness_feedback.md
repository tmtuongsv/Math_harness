# Harness Feedback (Giai đoạn 8)

1. **Hooks trong Antigravity (`.agents/hooks.json`):** Cả `PreToolUse`, `PostToolUse` (`post_edit_verify.py`), và `Stop` (`stop_gate.py`) đều **không chạy** trong môi trường Antigravity hiện tại (`.agents/hook_payloads.jsonl` không được tạo).
2. **`new_paper.py` + `claims_audit.py`:** Khi nhập một bài báo đơn (`main.tex`), các file mẫu trong `manuscript/sections/*.tex` (chứa `\label{thm:main}`) vẫn tồn tại và làm `claims_audit.py` báo lỗi thừa `thm:main`. Nên có tùy chọn `--empty` trong `new_paper.py` hoặc bỏ qua file mẫu khi nhập bài có sẵn.
3. **`build_latex.py` & `check_citations.py`:** Bắt buộc phải tách `\begin{thebibliography}` nội tuyến sang `literature/references.bib` thì mới qua được bước precheck.
4. **Điểm sáng lớn nhất:** Bộ 5 subagent `adversarial-referee` (đặc biệt là **Blind Proof Reconstruction** và **Referee A/B**) hoạt động rất hiệu quả, tự phát hiện được lỗi toán học cốt lõi trong `prop:darcy_1d_exact` tại $x=0$ mà tác giả dễ bỏ sót.
