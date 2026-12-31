# Hướng Dẫn Gửi Phản Biện Tính Mới Vòng Ý Tưởng — Round 2

- **Ý tưởng:** `2026-dunkl-hardy-symmetry-breaking`
- **Mã băm `blueprint.md`:** `f2e60d681153`
- **Quy tắc vàng:** **1 phiên chat mới hoàn toàn = 1 tệp `.md` trả về**, dùng tối thiểu **2 họ mô hình độc lập** (ví dụ: **Claude** + **GPT/o3** hoặc **Perplexity** + **Grok**).

---

## 1. Gửi Phản Biện Đầy Đủ (*Hostile Novelty Editor*)

- **Tệp gửi đi:** `full/01_hostile_novelty_editor.md`
- **Gợi ý mô hình:**
  - **Chat 1 (Claude Opus/Sonnet hoặc GPT-5/o3):** Tải/dán toàn bộ `full/01_hostile_novelty_editor.md` và nhắn thêm:
    > *"Hãy phản biện thật chặt theo đúng tiêu chuẩn chém đinh chặt sắt trong file này, kiểm tra kỹ trùng lặp tài liệu và trả về đúng 1 file Markdown đặt tên theo mẫu `round2_novelty_editor_<model-slug>_2026-dunkl-hardy-symmetry-breaking.md`."*
  - **Chat 2 (Perplexity / GPT có tìm kiếm web — khuyên dùng để quét tài liệu 2023–2026):** Gửi cùng tệp `full/01_hostile_novelty_editor.md` để quét trùng lặp trực tiếp trên arXiv / MathSciNet / tạp chí.
- **Lưu file trả về** (ví dụ đặt ngay vào `ideas/2026-dunkl-hardy-symmetry-breaking/novelty_pack/round2/replies/`):
  - `round2_novelty_editor_<model-slug>_2026-dunkl-hardy-symmetry-breaking.md`

## 2. Gửi Phản Biện Mù Tài Liệu (*Blind Novelty Probe* — Chống Thiên Kiến Neo)

- **Tệp gửi đi:** `blind/02_blind_novelty_probe.md` *(đã cắt sạch danh sách tài liệu & lời tự đánh giá tính mới của tác giả)*
- **Quan trọng:** Mở **một phiên chat hoàn toàn mới** (tốt nhất ở họ mô hình khác) và **CHỈ** gửi tệp `blind/02_blind_novelty_probe.md`, tuyệt đối không gửi kèm `blueprint.md` hay tệp ở mục 1.
- **Lưu file trả về:**
  - `round2_blind_novelty_<model-slug>_2026-dunkl-hardy-symmetry-breaking.md`

---

## 3. Nhập & Kiểm Chứng Kết Quả Vào Harness

Sau khi lưu các tệp `.md` trả về, chạy lệnh:

```bash
~/.venv/bin/python shared/scripts/idea_novelty_pack.py --idea 2026-dunkl-hardy-symmetry-breaking --import --round 2 \
  --review <duong_dan_editor_1.md> \
  --review <duong_dan_editor_2.md> \
  --blind <duong_dan_blind.md>
```

Script sẽ tự động:
1. Kiểm tra khớp `idea-pack-hash = f2e60d681153`, khớp số vòng `Round 2`, tên mô hình thật (chặn placeholder), đủ các mục bắt buộc và phán quyết rõ ràng.
2. Lưu nguyên văn toàn bộ phản hồi vào `ideas/2026-dunkl-hardy-symmetry-breaking/novelty_raw/round2/` (theo dõi Git).
3. Sinh bản tổng hợp **`ideas/2026-dunkl-hardy-symmetry-breaking/novelty_report.md`** (sẽ tự động được copy sang `papers/<slug>/docs/` khi chạy `new_paper.py --from-idea 2026-dunkl-hardy-symmetry-breaking`).
