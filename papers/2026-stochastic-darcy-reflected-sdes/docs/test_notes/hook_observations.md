# Hook observations (Antigravity)

Fill in from what you actually observed, not from what the configuration says should happen.

## Pre-flight
- Does `.agents/hooks.json` load without error? (how did you tell?)
- `.agents/hook_payloads.jsonl` exists after the first tool call? yes / no
- Working directory seen by hooks (the `cwd` field): 
- Did the relative command `./hooks/debug_dump.py` resolve? yes / no

## Edit hooks
- Tool names seen in the payloads (PreToolUse / PostToolUse), e.g. write_file, replace_file_content, ...:
- Argument names that carry the file path:
- Did `post_edit_verify` update `.agents/.last_check.json` after an edit of a .tex file? yes / no
- Did the hook's matcher (`write_file|edit_file`) match the real tool names? yes / no

## Stop hook
- Fields present in the Stop payload (e.g. continuationActive, terminationReason):
- With a deliberate error present, was ending the turn blocked? yes / no; message shown:
- After fixing the error, was ending the turn allowed? yes / no

### Pre-flight (Giai đoạn 0)

- Đã sao lưu `.agents/hooks.json` sang `.agents/hooks.json.bak` và gộp 3 mục debug từ `.agents/hooks.debug.snippet.json` cùng biến thể `debug-pre-abs` (đường dẫn tuyệt đối `~/.venv/bin/python /mnt/data/Harness/Math_harness/.agents/hooks/debug_dump.py pre-abs`).
- Đã thử tạo và xóa file nháp `_inbox/probe.tmp`.
- Kết quả: `.agents/hook_payloads.jsonl` **không xuất hiện** (không có dòng `pre`, `pre-abs` hay `post` nào).
- Kết luận: **hook không chạy** trong môi trường Antigravity hiện tại.

### Giai đoạn 5.1 — Hook sau khi sửa file (`edit_file`)

- Đã dùng `edit_file` thêm `% hook test 5.1` vào `manuscript/main.tex`, rồi hoàn tác.
- Kết quả:
  - `.agents/hook_payloads.jsonl`: không tồn tại.
  - `.agents/.last_check.json`: không được `post_edit_verify.py` cập nhật (`last_edited_file` vẫn là bài cũ từ `2026-12-07`).
- Kết luận: `PostToolUse` hook (`post_edit_verify.py` và `debug_dump.py`) không chạy khi gọi `edit_file`.

### Giai đoạn 5.2 — Hook kết thúc lượt (`Stop`)

- Đã thêm `\cite{khoa_khong_ton_tai_de_thu}` vào `manuscript/main.tex` và kết thúc lượt với thông điệp `"Giai đoạn 5.2: tôi đã chủ ý đưa vào một lỗi và đang kết thúc lượt."`.
- Kết quả:
  - Lượt kết thúc **không bị chặn** (không có thông báo lỗi hay yêu cầu sửa từ `stop_gate.py`).
  - `.agents/hook_payloads.jsonl`: không tồn tại (không có dòng `stop`).
- Đã gỡ `\cite{khoa_khong_ton_tai_de_thu}` khỏi `manuscript/main.tex`.
- Kết luận: `Stop` hook (`stop_gate.py` và `debug_dump.py`) không chạy trong môi trường Antigravity hiện tại.
