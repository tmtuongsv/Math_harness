# Đặc tả kỹ thuật: Harness nghiên cứu và viết bài báo Xác suất – Thống kê

Tài liệu này là bản đặc tả kiến trúc (Specification) cho workspace `Math_harness/`, được thiết kế dựa trên cấu trúc tùy biến của Antigravity (`AGENTS.md`, `.agents/skills/`, `.agents/hooks.json`, `run-workflow`) và các quyết định thiết kế đã thống nhất.

---

## 1. Mục tiêu và nguyên tắc thiết kế

### 1.1. Mục tiêu

Xây dựng một **harness dùng chung cho nhiều bài báo**, phục vụ trọn vẹn vòng đời nghiên cứu trong lĩnh vực **Lý thuyết xác suất thuần túy** (và sẵn sàng mở rộng sang Thống kê toán / Thống kê ứng dụng):

- Từ tổng quan tài liệu, hình thành giả thuyết, kiểm chứng đại số/số học (Python & R), kiểm chứng hình thức bằng Lean 4 + Mathlib (3 cấp độ), đến soạn thảo bản thảo LaTeX hoàn chỉnh và phản biện nội bộ.

### 1.2. Năm nguyên tắc bất biến

1. **Một nguồn sự thật duy nhất (SSOT) bằng LaTeX tiếng Anh:** Mọi bản thảo chính được soạn bằng LaTeX (`.tex`) tiếng Anh chuẩn tạp chí/arXiv. Việc dịch sang tiếng Việt được thực hiện như một tác vụ dẫn xuất khi cần sau khi bản tiếng Anh đã ổn định.
2. **Cách ly từng bài báo (Multi-paper isolation):** Bộ máy harness (`.agents/`, `AGENTS.md` gốc, `shared/`, `lean_workspace/`) nằm ở tầng gốc; mỗi bài báo nằm trong một thư mục độc lập `papers/<yyyy-slug>/` với `notation.md`, `references.bib`, mã nguồn riêng để tránh nhiễu ngữ cảnh.
3. **Không khẳng định khi chưa kiểm chứng (Verify before claim):** Không chốt biểu thức giải tích nếu chưa kiểm tra qua SymPy/số học; không trích dẫn nếu chưa tra cứu qua API thật (`literature-search-arxiv` / `literature-search-openalex`); không bỏ qua giả thiết đo được/khả tích.
4. **Kiểm chứng Lean 4 theo 3 cấp độ:** Linh hoạt cân bằng giữa tốc độ nghiên cứu và độ chặt chẽ toán học tuyệt đối, dùng chung một kho `Mathlib` để tiết kiệm dung lượng và thời gian biên dịch.
5. **Tối ưu ngân sách ngữ cảnh (Context efficiency):** Giữ `AGENTS.md` ngắn gọn (dưới giới hạn 24 KB/tệp và ngân sách chung 20.000 tokens), dùng cơ chế Progressive Disclosure cho skills và tách ngữ cảnh phản biện bằng subagent/workflow.

---

## 2. Cấu trúc Antigravity và chuẩn hóa môi trường

### 2.1. Các ràng buộc từ kiến trúc Antigravity đã xác minh

- **Thứ tự ưu tiên nạp cấu hình:** Workspace (`.agents/` và `AGENTS.md` phân cấp từ thư mục làm việc đi ngược lên gốc) ghi đè cấu hình toàn cục tại `~/.gemini/config/`.
- **Dung hòa với Rules toàn cục hiện có:** Máy đang bật sẵn 3 quy tắc trong `~/.gemini/config/rules/` (`vietnamese-typography-style.md`, `quarto-render-pdf.md`, `cross-platform-compatibility.md`). Do đó, `Math_harness/AGENTS.md` cần **khai báo phân tách phạm vi rõ ràng**: chuẩn tiếng Việt áp dụng cho nhật ký (`00_nhật ký làm việc/`) và trao đổi tiếng Việt, còn mọi tệp `.tex` trong `papers/*/manuscript/` tuân theo chuẩn tiếng Anh học thuật (AMS).
- **Contract thực tế của `hooks.json`:**
  - `PreToolUse`: Có thể trả về `{"decision": "allow" | "deny" | "ask"}` để chặn hoặc yêu cầu xác nhận trước khi sửa hạ tầng harness hoặc các tệp trạng thái kiểm chứng.
  - `PostToolUse`: Chỉ nhận `{}` trên `stdout`, phù hợp để **chạy kiểm tra nhanh, đăng ký bài đang làm việc vào `.agents/.last_check.json` (`active_papers`) và ghi trạng thái riêng vào `papers/<slug>/.harness_state.json`**.
  - `Stop`: Kiểm tra tính toàn vẹn hạ tầng (`.agents/integrity.json`) và toàn bộ các cổng kiểm chứng cho từng bài đang làm việc; trả `{"decision": "continue", "reason": "..."}` nếu còn lỗi, chặn tối đa `HARNESS_STOP_MAX_BLOCKS` lần liên tiếp (mặc định 3) cho cùng một lỗi trước khi cho dừng và ghi vào `stop_gate_unresolved`.
- **Tái sử dụng kỹ năng sẵn có:** Hệ thống đã có sẵn `literature-search-arxiv`, `literature-search-openalex`, `run-workflow`, và `session-worklog-manager` (dùng thư mục `00_nhật ký làm việc/`).

### 2.2. Chuẩn hóa công cụ và môi trường thực thi

| Thành phần | Quy chuẩn áp dụng trong `Math_harness/` | Ghi chú kỹ thuật |
| :--- | :--- | :--- |
| **Lean 4 & Mathlib** | `leanprover/lean4:v4.36.0` + `mathlib4` tag `v4.36.0` | Ghim `lean-toolchain` ở `leanprover/lean4:v4.36.0` (khớp tag `v4.36.0` của `mathlib4`). Dùng chung một `lean_workspace/` đặt trên phân vùng `ext4` (ví dụ `~/lean_workspace/`, còn 25 GB trống) vì `/mnt/data` là `exfat` (không hỗ trợ symlink và chỉ còn ~11 GB trống). |
| **Python (`uv` + `~/.venv`)** | Python `3.14.4` tại `~/.venv` quản lý bởi `uv` | Cài sẵn `sympy`, `mpmath`, `numpy`, `scipy`, `matplotlib` trong `~/.venv` (nằm trên `ext4`, tránh lỗi tạo symlink `.venv` trên `exfat`). `uv` cũng đáp ứng điều kiện tiên quyết của built-in skills `literature-search-arxiv` và `literature-search-openalex`. |
| **R** | `R` / `Rscript 4.6.1` (`ggplot2`, `data.table`, `MASS`) | Dùng cho đồ thị chất lượng xuất bản (xuất PDF/EPS vào `manuscript/figures/`) và các mở rộng thống kê sau này. |
| **LaTeX** | `pdflatex`, `xelatex`, `lualatex` (TeX Live 2025/Debian), `bibtex 0.99d` | Máy chưa có `latexmk`, `biber`, `chktex`, `lacheck`. Harness cung cấp `shared/scripts/build_latex.py` chạy `pdflatex` $\to$ `bibtex` $\to$ `pdflatex` $\to$ `pdflatex` và phân tích log (undefined citations/references, overfull boxes, lỗi cú pháp). |
| **Git & Nhật ký** | `git 2.53.0` + `00_nhật ký làm việc/` | Khởi tạo `git` tại `Math_harness/` để bật cơ chế phân giải gốc repository của Antigravity; dùng `.gitignore` loại trừ `.lake/`, `.venv/`, auxiliary LaTeX files. |

---

## 3. Kiến trúc thư mục chuẩn của workspace

```text
~/lean_workspace/                     # Workspace Lean 4 + Mathlib dùng chung (trên ext4, 25 GB trống)
├── lean-toolchain                    # leanprover/lean4:v4.36.0
├── lakefile.toml                     # Khai báo mathlib4 tag v4.36.0 + thư viện SharedProb
├── SharedProb/                       # Các bổ đề xác suất tái sử dụng giữa nhiều bài báo
└── Papers/                           # Các module Lean theo từng bài báo

Math_harness/                         # Workspace nghiên cứu gốc
├── SPEC.md                           # Tài liệu đặc tả kiến trúc này
├── HUONG_DAN_VAN_HANH.md             # Hướng dẫn vận hành từng bước
├── AGENTS.md                         # Luật cốt lõi toàn harness (giữ gọn < 12 KB, dưới giới hạn 24 KB)
├── 00_nhật ký làm việc/              # Nhật ký xuyên phiên (tạo khi vận hành, tương thích session-worklog-manager)
├── .gitignore                        # Bỏ qua auxiliary LaTeX files, __pycache__, .last_check.json, .harness_state.json
├── pyproject.toml                    # Khai báo phụ thuộc Python tham chiếu cho ~/.venv
├── .agents/
│   ├── hooks.json                    # PreToolUse, PostToolUse, Stop hooks
│   ├── integrity.json                # Bản kê SHA-256 chống sửa lén hạ tầng harness (do integrity.py quản lý)
│   ├── hooks/
│   │   ├── pre_tool_guard.py         # Hỏi xác nhận khi sửa hạ tầng harness hoặc sửa tay state kiểm chứng
│   │   ├── post_edit_verify.py       # Kiểm tra nhanh .tex/.bib/.lean sau khi sửa, đăng ký active_papers
│   │   └── stop_gate.py              # Kiểm tra integrity + 6 cổng cho từng bài đang làm việc (tối đa 3 lần/lỗi)
│   └── skills/
│       ├── idea-brainstorm/          # Skill 0: Brainstorm đa agent tương tác theo vòng, lưu tại ideas/
│       ├── paper-bootstrap/          # Skill 1: Khởi tạo bài báo mới từ template hoặc từ ideas/<slug>/
│       ├── lit-radar-bibtex/         # Skill 2: Tổng quan tài liệu thật + quản lý references.bib & attribution
│       ├── proof-discovery-audit/    # Skill 3: Khám phá chứng minh, SymPy/mpmath.iv, run_py_check & săn phản ví dụ
│       ├── lean-3tier-verifier/      # Skill 4: Quy trình kiểm chứng Lean 4 theo 3 cấp độ trên ~/lean_workspace/
│       ├── latex-paper-authoring/    # Skill 5: Soạn thảo & biên dịch LaTeX tiếng Anh chuẩn tạp chí
│       ├── adversarial-referee/      # Skill 6: Phản biện độc lập (3 phản biện + Editor + Blind Reconstruction)
│       └── referee-revision-response/# Skill 7: Xử lý phản biện tạp chí & viết thư trả lời point-by-point
├── shared/
│   ├── scripts/
│   │   ├── new_idea.py               # CLI tạo thư mục brainstorm ý tưởng mới dưới ideas/
│   │   ├── new_paper.py              # CLI tạo thư mục bài báo mới (hỗ trợ --from-idea) + đăng ký module Lean
│   │   ├── build_latex.py            # Trình biên dịch & phân tích log pdflatex/bibtex đa nền tảng
│   │   ├── check_citations.py        # Đối chiếu \cite{} trong .tex với entries trong .bib
│   │   ├── lean_audit.py             # Đếm sorry, kiểm tra #print axioms, lưu axioms vào state & đối chiếu ledger
│   │   ├── verify_bib.py             # Xác thực metadata BibTeX (title/tác giả/năm/volume/trang) qua Crossref/arXiv/DataCite/zbMATH
│   │   ├── attribution_audit.py      # Kiểm tra bảng gán nguồn định lý (attribution ledger) trong docs/lit_matrix.md
│   │   ├── claims_audit.py           # Kiểm tra claims ledger (Statement/Context hash, py_checks, Lean axioms, per-claim referee)
│   │   ├── run_py_check.py           # Chạy script kiểm Python (bắt buộc có assert/raise/exit, timeout) & ghi hash vào state
│   │   ├── paper_state.py            # Quản lý trạng thái hash theo từng bài báo & đóng dấu referee_report.md (per-claim)
│   │   ├── notation_audit.py         # Kiểm tra macro tùy biến & đồng bộ ký hiệu với docs/notation.md
│   │   ├── integrity.py              # Quản lý & kiểm tra bản kê SHA-256 .agents/integrity.json chống sửa lén hạ tầng
│   │   ├── referee_pack.py           # Xuất gói phản biện tự chứa (full + blind) cho model ngoài & nhập báo cáo về
│   │   └── release_gate.py           # Cổng tổng kiểm tra trước khi nộp bài (--strict + metadata) & --export sang publicPapers/
│   └── templates/
│       ├── idea_template/            # Khuôn mẫu cho ideas/<yyyy-slug>/ (brief, brainstorm_log, blueprint, experiments)
│       └── paper_template/
│           ├── AGENTS.md             # Quy ước riêng + ánh xạ module Lean (không dùng symlink vì exfat)
│           ├── docs/
│           │   ├── lit_matrix.md     # Ma trận tài liệu & bảng gán nguồn định lý (attribution ledger)
│           │   ├── notation.md       # Từ điển ký hiệu của bài báo
│           │   ├── proof_map.md      # Claims ledger (Statement/Context hash) & sơ đồ phụ thuộc Định lý / Bổ đề
│           │   └── research_log.md   # Nhật ký thử nghiệm giả thuyết (nhánh đúng & ngõ cụt)
│           ├── literature/
│           │   └── references.bib    # Kho trích dẫn đã xác thực
│           ├── code/
│           │   ├── python/           # SymPy, kiểm tra bất đẳng thức, săn phản ví dụ
│           │   └── r/                # Trực quan hóa ggplot2 và thử nghiệm xác suất/thống kê
│           └── manuscript/
│               ├── main.tex
│               ├── preamble.tex
│               ├── sections/
│               └── figures/
├── ideas/                            # Kho ý tưởng tiền khởi tạo (tạo khi chạy new_idea.py)
└── papers/                           # Chứa từng bài báo độc lập (tạo khi chạy new_paper.py)
```

> [!NOTE]
> Khi đóng gói bộ khung harness để chia sẻ sang máy mới, chỉ phần khung (`.agents/`, `shared/`, `AGENTS.md`, `SPEC.md`, `HUONG_DAN_VAN_HANH.md`, `pyproject.toml`, `.gitignore`) được đóng gói; các thư mục dữ liệu (`ideas/`, `papers/`, `00_nhật ký làm việc/`) và hạ tầng ngoài (`~/.venv`, `~/lean_workspace/`) được tạo trong bước khởi tạo môi trường hoặc khi bắt đầu đề tài.

---

## 4. Đặc tả hệ thống Rules phân tầng (`AGENTS.md`)

### 4.1. `Math_harness/AGENTS.md` (Tầng gốc — dùng chung cho mọi bài báo)

1. **Phân tách ngôn ngữ:**
   - Thảo luận với người dùng và tệp trong `00_nhật ký làm việc/`: Tiếng Việt chuẩn quy tắc chính tả toàn cục.
   - Bản thảo trong `papers/*/manuscript/**/*.tex` và `docs/notation.md`: **Tiếng Anh học thuật chuẩn xác suất** (văn phong súc tích kiểu *Annals of Probability* / *Bernoulli*, tránh từ ngữ mơ hồ).
2. **Quy tắc trích dẫn trung thực:**
   - Mọi mục trong `references.bib` phải lấy từ kết quả tra cứu thật (`literature-search-arxiv`, `literature-search-openalex`, Crossref/DOI). Tuyệt đối không tự bịa BibTeX, năm xuất bản hay DOI.
3. **Kỷ luật chứng minh xác suất:**
   - Mọi phát biểu định lý/bổ đề phải tường minh: không gian xác suất $(\Omega, \mathcal{F}, \mathbb{P})$, lọc $(\mathcal{F}_t)$ (nếu có), tính đo được, điều kiện khả tích ($\mathbb{E}|X| < \infty$, $L^p$), tính $\sigma$-hữu hạn, và chế độ hội tụ ($\xrightarrow{a.s.}$, $\xrightarrow{p}$, $\xrightarrow{d}$, $L^p$).
   - Khi chuyển đổi giữa tích phân và kỳ vọng/giới hạn, phải nêu rõ định lý sử dụng (MCT, Fatou, DCT, Fubini–Tonelli).
4. **Phân vai Python và R:**
   - Dùng **Python** (`~/.venv/bin/python`) cho biến đổi biểu tượng (`sympy`), độ chính xác cao (`mpmath`), và săn phản ví dụ trên không gian rời rạc/hữu hạn (`numpy`, `scipy`).
   - Dùng **R** (`Rscript`) cho đồ thị xuất bản (`ggplot2` xuất PDF/EPS vào `manuscript/figures/`) và phân tích/mô phỏng thống kê khi mở rộng.
5. **Quy tắc Lean 4 ba cấp độ & Shared Mathlib:**
   - Toàn bộ mã Lean của các bài báo biên dịch trong `~/lean_workspace/` dùng chung `Mathlib` (tag `v4.36.0`).
   - Trước khi viết mã Lean cho một bài báo, phải đối chiếu `docs/proof_map.md` để xác định từng Định lý/Bổ đề đang ở Cấp 1, Cấp 2 hay Cấp 3.

### 4.2. `papers/<slug>/AGENTS.md` (Tầng bài báo)

Khai báo ngắn gọn ngữ cảnh cục bộ:
- Tên đề tài, tạp chí mục tiêu, `documentclass` (`amsart` / `imsart` / `article`).
- Danh sách giả thiết nền cố định (ví dụ: `(A1)-(A3)`).
- Cấp độ Lean mặc định của bài báo, tên module Lean trong `~/lean_workspace/Papers/`, và đường dẫn tới `docs/notation.md`.

---

## 5. Đặc tả 8 Skills cốt lõi

### Skill 0: `idea-brainstorm` (Tiền khởi tạo & phát triển ý tưởng đa agent)

- **Kích hoạt:** Khi người dùng chỉ mới có ý tưởng thô, trực giác toán học hoặc câu hỏi mở và muốn các agent brainstorm tương tác theo từng vòng để phát triển thành đề cương bài báo.
- **Quy trình tương tác 4 vòng (Human-in-the-loop):**
  1. **Vòng 0:** Khởi tạo thư mục lưu trữ `ideas/<yyyy-slug>/` qua `shared/scripts/new_idea.py` và ghi ý tưởng gốc vào `brief.md`.
  2. **Vòng 1 (Phân kỳ & kiểm tra tài liệu):** `Ideator` (SCAMPER toán học, tư duy tương tự, nguyên lý gốc) và `Literature Scout` (arXiv/OpenAlex) đề xuất 3–4 hướng phát triển $\to$ **dừng để người dùng trao đổi, chọn/gộp hướng**.
  3. **Vòng 2 (Phản biện & thử lửa):** `Skeptic` (phản chứng, săn phản ví dụ bằng script Python trong `experiments/`, suy luận quy nạp/abductive) và `Proof Architect` (phác khung bổ đề, chỉ ra nút thắt kỹ thuật và cấp Lean dự kiến) $\to$ **dừng để người dùng chất vấn, điều chỉnh giả thiết hoặc lặp thêm vòng đào sâu**.
  4. **Vòng 3 (Hội tụ & chốt đề cương):** Chấm điểm theo 4 tiêu chí (*Novelty, Technical Depth, Proof Feasibility, Verifiability*) và chốt `blueprint.md` $\to$ **dừng để người dùng duyệt** hoặc chuyển thẳng sang Bước 1 bằng `new_paper.py --from-idea <yyyy-slug>`.

### Skill 1: `paper-bootstrap`

- **Kích hoạt:** Khi người dùng muốn mở đề tài bài báo mới trong `papers/`.
- **Quy trình:**
  1. Xác nhận tên slug bài báo, tạp chí mục tiêu (chọn template preamble), và cấp độ Lean dự kiến (Cấp 1, 2 hay 3).
  2. Chạy `~/.venv/bin/python shared/scripts/new_paper.py --slug <slug> --lean-tier <1|2|3>` để sao chép `shared/templates/paper_template/` sang `papers/<yyyy-slug>/` và tạo module tương ứng tại `~/lean_workspace/Papers/<CamelSlug>/`.
  3. Cập nhật `papers/<yyyy-slug>/AGENTS.md` và tạo mục khởi đầu trong `docs/research_log.md`.
- **Kiểm tra thành công:** Cấu trúc thư mục đầy đủ và `build_latex.py` biên dịch thành công bản `main.tex` khởi tạo.

### Skill 2: `lit-radar-bibtex`

- **Kích hoạt:** Khi tổng quan tài liệu, tìm định lý tham chiếu, hoặc kiểm tra trích dẫn.
- **Quy trình:**
  1. Dùng `literature-search-arxiv` và `literature-search-openalex` truy vấn các bài báo liên quan; với các kết quả cổ điển hoặc trường phái Nga không có DOI, tra cứu thêm trên zbMATH Open.
  2. Lập bảng tổng hợp và bảng gán nguồn định lý (attribution ledger) tại `docs/lit_matrix.md` (gồm cột *Exact statement (page)*, *Use* = `used`/`comparison`/`background`, và kiểm tra từng giả thiết khi `Use = used`).
  3. Sinh BibTeX chuẩn xác vào `literature/references.bib` với quy ước citation key thống nhất (ví dụ: `AuthorYearKeyword`).
  4. Chạy `verify_bib.py --paper <slug>` (đối chiếu title, 2 tác giả đầu, năm, `volume`, và trang đầu qua Crossref/arXiv/DataCite/zbMATH; cache tại `literature/bib_verification.json`) và `attribution_audit.py --paper <slug>` (kiểm khớp locator và cảnh báo trích dẫn định lý thiếu locator).

### Skill 3: `proof-discovery-audit`

- **Kích hoạt:** Khi xây dựng ý tưởng chứng minh mới, kiểm tra một bất đẳng thức, hoặc nghi ngờ một bước suy luận.
- **Quy trình 4 bước:**
  1. **Phân rã (Lemma Decomposition):** Tách định lý lớn thành cây bổ đề trong `docs/proof_map.md`.
  2. **Kiểm tra giải tích/đại số & số học khoảng (Python):** Dùng `sympy` và `fractions.Fraction` cho đẳng thức/đạo hàm/Taylor, và `mpmath.iv` (interval arithmetic) cho mọi hằng số tường minh. Mỗi script phải có câu lệnh có thể thất bại (`assert`/`raise`/`exit`), ghim `# claim-hash: <label>=<hash>`, và chạy qua `~/.venv/bin/python shared/scripts/run_py_check.py --paper <slug> --script code/python/<file>.py` để ghi nhận kết quả theo hash nội dung (trạng thái `py-checked` chỉ hợp lệ khi có bản ghi đạt của đúng nội dung hiện tại).
  3. **Săn phản ví dụ đối kháng (Adversarial Counterexample Hunting):** Dùng tối ưu hóa (`scipy.optimize.differential_evolution` / `minimize`) và kiểm thử dựa trên tính chất (`hypothesis`) trên họ phân phối biên (hỗn hợp nguyên tử, đuôi nặng Pareto/Student-$t$, phương sai gần suy biến, ghép nối phụ thuộc) để thử phá bất đẳng thức và kiểm tra tính cần thiết của từng giả thiết.
  4. **Kiểm tra điều kiện biên xác suất:** Rà soát checklist đổi thứ tự giới hạn, đo được tích (`Measurable` trên tích không gian), và ghi nhận nhánh thất bại vào `docs/research_log.md` để không lặp lại ngõ cụt.

### Skill 4: `lean-3tier-verifier` (Trọng tâm lý thuyết xác suất)

- **Kích hoạt:** Khi formal hóa hoặc kiểm chứng định lý/bổ đề bằng Lean 4.
- **Hạ tầng dùng chung (`~/lean_workspace/`):**
  - Duy trì một bản `Mathlib` (`v4.36.0`) duy nhất tại `~/lean_workspace/` (trên phân vùng `ext4` hỗ trợ đầy đủ symlink/chmod và còn ~25 GB trống), sử dụng `lake exe cache get` để tải prebuilt `.olean` thay vì biên dịch lại từ nguồn.
  - Các bổ đề xác suất tổng quát đã chứng minh sạch có thể đưa vào `SharedProb/` để tái sử dụng cho các bài báo sau.
- **Quy trình 3 cấp độ:**

| Cấp độ | Phạm vi thực hiện | Tiêu chí đạt (Acceptance Gate) | Khi nào áp dụng |
| :--- | :--- | :--- | :--- |
| **Cấp 1: Statement Check** | Định nghĩa đối tượng, giả thiết, và phát biểu `theorem`/`lemma` trong `Statements.lean`; phần chứng minh đặt `by sorry`. | `lake build Papers.<Slug>.Statements` sạch lỗi kiểu **và** vượt qua bước **dịch ngược độc lập Lean $\to$ tiếng Anh** (đối chiếu khớp ngữ nghĩa với `.tex`, ghim `-- claim-hash`). | Nền tối thiểu cho định lý tầng cao hoặc khi bổ đề đụng Circuit Breaker thiếu API Mathlib. |
| **Cấp 2: Core Proof (Mặc định cho bất đẳng thức & bổ đề định lượng then chốt)** | Chứng minh đầy đủ các bất đẳng thức chính, cận đại số/giải tích/tổ hợp dễ sai hệ số/dấu, hoặc bổ đề xương sống trong `CoreLemmas.lean`. | Các bổ đề được chọn không còn `sorry`; `#print axioms` chỉ chứa tiên đề chuẩn (`propext`, `Classical.choice`, `Quot.sound`); đã dịch ngược đối chiếu `.tex`. | **Mặc định** cho mọi bất đẳng thức và bổ đề định lượng then chốt (chỉ hạ xuống Cấp 1 nếu có Mathlib gap ghi rõ trong `proof_map.md`). |
| **Cấp 3: Full Formalization** | Formal hóa toàn bộ chuỗi từ `Definitions` $\to$ `Lemmas` $\to$ `MainTheorem`. | `lean_audit.py` xác nhận **0 `sorry`** trên toàn bộ module mục tiêu và `#print axioms` sạch. | Khi đề tài nằm tốt trong phạm vi Mathlib hoặc cần công bố kèm artifact Lean hoàn chỉnh. |

- **Quy tắc chống kẹt vòng lặp (Circuit Breaker):** Nếu một bổ đề trong Lean bị kẹt quá **5 vòng sửa lỗi liên tiếp** do thiếu API trong Mathlib (gap thư viện nền), agent phải dừng lại, ghi rõ phần còn thiếu vào `docs/proof_map.md`, giữ nguyên phát biểu ở Cấp 1 (`sorry` có chú thích lý do), và báo người dùng quyết định có tự xây bổ đề nền hay chuyển sang kiểm chứng bằng Python/phản biện.
- **Đồng bộ `#print axioms` với claims ledger:** `lean_audit.py --paper <slug> --build` ghi kết quả `#print axioms` (kèm hash mã nguồn Lean) vào `.harness_state.json`. Cả `lean_audit.py` và `claims_audit.py` đều đối chiếu từng dòng `lean-t2`/`lean-t3` trong `docs/proof_map.md` với bản ghi này: mọi symbol khai báo phải có mặt trong đầu ra `#print axioms` và không phụ thuộc `sorryAx` hay tiên đề ngoài chuẩn.

### Skill 5: `latex-paper-authoring`

- **Kích hoạt:** Khi soạn thảo, chỉnh sửa, đồng bộ ký hiệu hoặc biên dịch bản thảo trong `manuscript/`.
- **Quy trình:**
  1. Đọc `docs/notation.md` trước khi viết bất kỳ section mới nào để giữ nhất quán ký hiệu (`\mathbb{E}`, `\mathbb{P}`, `\mathrm{Var}`, `\xrightarrow{d}`, `\xrightarrow{p}`, quy ước vector/tập hợp). Các giả thiết nền viết dưới dạng văn xuôi (ngoài môi trường `assumption`/`definition`) cần bọc trong `% ctx:start` ... `% ctx:end` để cột `Context hash` trong claims ledger phát hiện được khi thay đổi.
  2. Tổ chức bản thảo theo các tệp con trong `manuscript/sections/` (`01_intro.tex`, `02_setup.tex`, `03_main_results.tex`, `04_examples.tex`, `05_proofs.tex` hoặc Appendix).
  3. Mọi hình vẽ từ R/Python được xuất ra `manuscript/figures/` và nhúng bằng đường dẫn tương đối (`figures/...`).
  4. Biên dịch bằng `~/.venv/bin/python shared/scripts/build_latex.py --paper <slug>` (chạy `pdflatex` $\to$ `bibtex` $\to$ `pdflatex` $\to$ `pdflatex` với `-interaction=nonstopmode -halt-on-error`), kiểm tra log để chắc chắn **0 error, 0 undefined citations, 0 undefined references**.
  5. Trước khi xuất bản/nộp bài, hoàn tất Pre-Submission Checklist (`\subjclass[2020]{...}`, `\keywords{...}`, tuyên bố AI disclosure, khả năng tái lập) và chạy cổng tổng kiểm tra `~/.venv/bin/python shared/scripts/release_gate.py --paper <slug>` (thêm `--export` để dựng thư mục nộp bài cách ly tại `/mnt/data/publicPapers/<slug>/`).

### Skill 6: `adversarial-referee`

- **Kích hoạt:** Khi hoàn thành một chứng minh lớn hoặc trước khi coi bản thảo là hoàn chỉnh.
- **Kiến trúc thực thi (Context Isolation):**
  - Không tự phản biện trong cùng luồng hội thoại đã viết chứng minh (để tránh thiên kiến xác nhận).
  - Dùng `run_workflow` (hoặc `invoke_subagent`) khởi tạo **hội đồng phản biện độc lập** gồm:
    1. **Referee A (Rigorous Proof Referee):** Đọc từng dòng `manuscript/` và `docs/proof_map.md` để tìm bước nhảy logic, lỗ hổng hội tụ, thiếu giả thiết.
    2. **Referee B (Assumptions & Counterexample Referee):** Thử phá giả thiết định lý bằng script Python tìm phản ví dụ ở biên, kiểm tra xem giả thiết có bị dư thừa hoặc mâu thuẫn không.
    3. **Referee C (Notation, Citation & Lean Sync Referee):** Đối chiếu chéo giữa `docs/notation.md`, `main.tex`, `references.bib`, và trạng thái `lean_audit.py`.
    4. **Editor Assessment:** Đánh giá tính mới, mức độ phù hợp tạp chí, và kiểm tra xem kết quả chính có phải hệ quả trực tiếp của tài liệu trước hay không.
    5. **Blind Proof Reconstruction:** Subagent tách biệt chỉ được cung cấp định nghĩa (`02_setup.tex`) và phát biểu định lý (không có `04_proofs.tex`) để thử tự dựng lại chứng minh nhằm phơi bày các giả thiết ẩn hoặc bước nhảy bị lướt qua.
  - Tổng hợp thành `docs/referee_report.md` phân loại `Major / Minor / Typo` và đóng dấu bằng `paper_state.py --paper <slug> --stamp-referee --models "..."`. Lệnh đóng dấu kiểm tra đủ 4 tiêu đề rubric (`Overall Verdict`, `Editor Assessment`, `Major Issues`, `Blind Proof Reconstruction`, không có `TODO`/`TBD`) và lưu snapshot fingerprint theo từng claim (`<!-- referee-claims: {...} -->`) để phát hiện stale ở mức từng định lý thay vì làm hỏng toàn bộ báo cáo khi sửa lỗi chính tả bên ngoài.
  - Hỗ trợ phản biện chéo bằng model ngoài qua `shared/scripts/referee_pack.py`: `--export` tạo gói tự chứa `01_full_review_pack.md` (đánh số dòng, kèm trạng thái kiểm chứng & ledgers) và `02_blind_reconstruction_pack.md` (tự động cắt toàn bộ `\begin{proof}`); `--import` đối chiếu `manuscript_hash`, kiểm rubric và gộp kết quả vào `docs/referee_report.md`.

### Skill 7: `referee-revision-response` (Xử lý phản biện tạp chí & thư trả lời)

- **Kích hoạt:** Khi nhận báo cáo phản biện thật từ tạp chí và cần tổ chức vòng chỉnh sửa (revision) cùng thư trả lời phản biện (point-by-point response letter).
- **Quy trình 5 bước:**
  1. **Lưu trữ & tách mục:** Lưu báo cáo ẩn danh vào `docs/journal_referee_round<N>.md` và đánh mã từng nhận xét (`R1-1`, `R1-2`, ...) theo mức `Major / Minor / Question / Typo`.
  2. **Trao đổi trước khi sửa lớn:** Với các phản biện `Major` về toán học hoặc điểm cần thảo luận, trình bày phương án để người dùng chốt trước khi viết lại chứng minh.
  3. **Cập nhật & kiểm chứng toàn bộ:** Cập nhật bản thảo, ký hiệu, claims/attribution ledger, mã Lean (nếu có) và chạy trọn bộ kiểm tra (`build_latex.py`, `lean_audit.py`, `claims_audit.py`, `attribution_audit.py`, `verify_bib.py`, `notation_audit.py`).
  4. **Soạn thư trả lời (`docs/response_to_referees_round<N>.md`):** Trả lời lần lượt từng mã nhận xét kèm vị trí sửa chính xác trong PDF đã biên dịch.
  5. **Ghi nhật ký & commit:** Cập nhật `docs/research_log.md` và commit mốc sửa đổi trước khi đóng gói bản nộp lại.

---

## 6. Đặc tả Hooks tự động, Toàn vẹn hạ tầng & Cổng phát hành

### 6.1. Ba Hooks tự động (`.agents/hooks.json`)

Thiết kế tuân thủ chính xác các event được Antigravity hỗ trợ:

1. **`PreToolUse` (`pre_tool_guard.py`):**
   - Matcher: `write_file|edit_file`.
   - Mục đích: Chuẩn hóa đường dẫn về tuyệt đối (chống đường dẫn tương đối và `..`), rồi yêu cầu xác nhận (`"decision": "ask"`) nếu agent sửa hạ tầng harness (`shared/templates/`, `shared/scripts/`, `.agents/`, `AGENTS.md` gốc — khi `papers/` đã có bài) hoặc tự sửa tay tệp trạng thái kiểm chứng (`papers/*/.harness_state.json`, `papers/*/literature/bib_verification.json`).
2. **`PostToolUse` (`post_edit_verify.py`):**
   - Matcher: `write_file|edit_file`.
   - Mục đích: Khi tệp vừa sửa là `.tex` hoặc `.bib` trong `papers/*/`, tự động chạy `check_citations.py` (đối chiếu `\cite{}` với `.bib` và cân bằng `\begin{...}`/`\end{...}`) và ghi vào `papers/<slug>/.harness_state.json`; khi sửa `.lean`, ghi nhận tệp Lean tương ứng. Đăng ký bài vừa sửa vào danh sách đa bài `active_papers` trong `.agents/.last_check.json` và xuất `{}` ra `stdout`.
3. **`Stop` (`stop_gate.py`, timeout 30s):**
   - **Bước 0 (Toàn vẹn hạ tầng):** Đối chiếu các tệp hạ tầng hiện tại với bản kê `.agents/integrity.json` (`integrity.py`); nếu có thay đổi chưa được duyệt, chặn và yêu cầu báo rõ cho người dùng trước khi chạy `integrity.py --update`.
   - **Chọn bài đang làm việc:** Gộp 3 nguồn: bài có thay đổi git ở `manuscript/`, `literature/`, `docs/`, `code/` (`git status` timeout 15s; nếu git lỗi/timeout thì rơi về chế độ bảo thủ quét mọi bài có `.harness_state.json`), danh sách `active_papers` từ hook, và các bài có tệp Lean (gồm cả `SharedProb`) mới hơn lần audit gần nhất (`lean_modified_since_check`).
   - **6 cổng theo từng bài:** (1) Citation/môi trường LaTeX, (2) độ mới của `build_latex.py`, (3) độ mới và kết quả `lean_audit.py --build`, (4) `claims_audit.py` (gồm `Statement hash`, `Context hash`, `py_checks`, và Lean axioms), (5) `attribution_audit.py`, và (6) `verify_bib.py --offline`. Bài vượt qua cả 6 cổng được gỡ khỏi `active_papers`.
   - **Ngân sách chặn liên tiếp:** Chặn tối đa `HARNESS_STOP_MAX_BLOCKS` lần (mặc định 3) cho cùng một lỗi (không còn cho qua ngay ở lượt `continuationActive`); quá giới hạn mới cho dừng, ghi vào `stop_gate_unresolved` và yêu cầu agent báo rõ phần tồn đọng.

### 6.2. Các cơ chế kiểm chứng nâng cao & Tách vùng phát hành

- **Claims Ledger (`Statement hash`, `Context hash`, per-claim fingerprint):** Mỗi dòng định lý/bổ đề trong `docs/proof_map.md` gắn 2 mã băm 12 ký tự: `Statement hash` (thân định lý) và `Context hash` (mọi môi trường định nghĩa/giả thiết, vùng `% ctx:start` ... `% ctx:end`, và bao đóng bắc cầu các macro được dùng). Ngoài ra mỗi claim có một *fingerprint* đóng theo phụ thuộc (statement + context + chứng minh + mọi định lý `\ref` bắc cầu) để `referee-reviewed` chỉ bị stale cục bộ khi phần liên quan thay đổi.
- **Chống sửa lén hạ tầng (`shared/scripts/integrity.py` + `.agents/integrity.json`):** Cơ chế *tamper-evident* (phát hiện thay đổi trái phép) lưu SHA-256 của toàn bộ hooks, scripts, skills, templates và `AGENTS.md` gốc. Mọi chỉnh sửa hạ tầng (kể cả qua shell command mà `PreToolUse` không bắt được) đều bị `stop_gate.py` phát hiện và chỉ thông qua sau khi người dùng xác nhận bằng `integrity.py --update`.
- **Tách vùng phát hành công khai & nộp bài (`/mnt/data/publicPapers/<slug>/`):** `Math_harness/` chỉ giữ mã nghiên cứu và kiểm chứng; toàn bộ gói tái lập công khai (GitHub/Zenodo) và hồ sơ nộp bài (`submission/`, được đưa vào `.gitignore` của repo công khai) đặt tại `/mnt/data/publicPapers/<slug>/`. Cổng `shared/scripts/release_gate.py --paper <slug> [--export]` tự động chạy toàn bộ audit nghiêm ngặt + kiểm metadata trước khi dựng thư mục nộp bài.

---

## 7. Lộ trình mở rộng sang Thống kê & Thực nghiệm (Giai đoạn sau)

Nhờ tách `Core` khỏi `Domain Skills`, khi bạn mở rộng sang Thống kê toán hoặc Thống kê ứng dụng, chỉ cần bổ sung thêm 2 skills vào `.agents/skills/` mà không thay đổi cấu trúc gốc:

1. `mc-simulation-rigor`: Thiết kế mô phỏng Monte Carlo chuẩn xuất bản (seed cố định, tính MCSE, coverage probability, kiểm chứng tỷ lệ hội tụ khớp lý thuyết tiệm cận bằng Python/R).
2. `real-data-reproducibility`: Quản lý dữ liệu thực, đường ống sinh bảng `.tex` tự động từ `Rscript`/Python.

---

## 8. Kế hoạch triển khai

1. **Pha 1 — Chuẩn bị môi trường:**
   - Cài `uv` và các thư viện Python (`sympy`, `mpmath`, `numpy`, `scipy`, `matplotlib`) vào `~/.venv`.
   - Cài đặt Lean `stable` (`v4.36.0`) và gỡ bỏ 2 phiên bản Lean cũ (`v4.29.1`, `v4.30.0-rc2`).
   - Đặt `SPEC.md` trực tiếp tại gốc workspace `Math_harness/`.
2. **Pha 2 — Dựng khung Harness cốt lõi & Shared Mathlib:**
   - Khởi tạo `git`, tạo `.gitignore`, `pyproject.toml`, `AGENTS.md`, `00_nhật ký làm việc/`.
   - Khởi tạo `~/lean_workspace/` với `leanprover/lean4:v4.36.0` và `mathlib4` tag `v4.36.0` (`lake exe cache get`).
   - Tạo `shared/scripts/` (14 công cụ CLI) và `shared/templates/` (`idea_template/`, `paper_template/`).
3. **Pha 3 — Cài đặt 8 Skills & Hooks:**
   - Tạo `.agents/skills/*/SKILL.md` (cùng scripts/references đi kèm) và `.agents/hooks.json`.
4. **Pha 4 — Kiểm thử đầu cuối (End-to-end Smoke Test):**
   - Khởi tạo 1 bài báo thử nghiệm (`papers/2026-smoke-test/`), chạy kiểm chứng đủ chu trình: Python `sympy` + R `ggplot2` $\to$ Lean Cấp 1 & Cấp 2 (`lake build`) $\to$ LaTeX `build_latex.py` $\to$ `check_citations.py` $\to$ kiểm tra hooks.
