# Friction log

One entry per problem or surprise, in order. Keep exact commands and the FULL error text (no summaries of tracebacks).

| # | Phase | What I was doing | Command | What happened (exact output) | Workaround / decision | Time lost (min) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | | | | | | |

### Giai đoạn 2 — Biên dịch và thư mục tham khảo

1. Chạy `~/.venv/bin/python shared/scripts/build_latex.py --paper papers/2026-stochastic-darcy-reflected-sdes` (exit code 1):
```
PRECHECK ERROR: Missing BibTeX entry for \cite{berkowitz2006}
PRECHECK ERROR: Missing BibTeX entry for \cite{cheridito2003}
PRECHECK ERROR: Missing BibTeX entry for \cite{dagan1989}
PRECHECK ERROR: Missing BibTeX entry for \cite{freidlin1985}
PRECHECK ERROR: Missing BibTeX entry for \cite{gelhar1993}
PRECHECK ERROR: Missing BibTeX entry for \cite{ghanem1991}
PRECHECK ERROR: Missing BibTeX entry for \cite{gobet2000}
PRECHECK ERROR: Missing BibTeX entry for \cite{karhunen1947}
PRECHECK ERROR: Missing BibTeX entry for \cite{lions1984}
PRECHECK ERROR: Missing BibTeX entry for \cite{mandelbrot1968}
PRECHECK ERROR: Missing BibTeX entry for \cite{neupauer2001}
PRECHECK ERROR: Missing BibTeX entry for \cite{salamons2006}
PRECHECK ERROR: Missing BibTeX entry for \cite{skorokhod1961}
PRECHECK ERROR: Missing BibTeX entry for \cite{tompson1990}
```

2. Chạy `~/.venv/bin/python shared/scripts/check_citations.py --paper papers/2026-stochastic-darcy-reflected-sdes` (exit code 1):
```
Paper: /mnt/data/Harness/Math_harness/papers/2026-stochastic-darcy-reflected-sdes
TeX files: 6 | Bib entries: 0 | Cited keys: 14
ERROR: Missing BibTeX entry for \cite{berkowitz2006}
ERROR: Missing BibTeX entry for \cite{cheridito2003}
ERROR: Missing BibTeX entry for \cite{dagan1989}
ERROR: Missing BibTeX entry for \cite{freidlin1985}
ERROR: Missing BibTeX entry for \cite{gelhar1993}
ERROR: Missing BibTeX entry for \cite{ghanem1991}
ERROR: Missing BibTeX entry for \cite{gobet2000}
ERROR: Missing BibTeX entry for \cite{karhunen1947}
ERROR: Missing BibTeX entry for \cite{lions1984}
ERROR: Missing BibTeX entry for \cite{mandelbrot1968}
ERROR: Missing BibTeX entry for \cite{neupauer2001}
ERROR: Missing BibTeX entry for \cite{salamons2006}
ERROR: Missing BibTeX entry for \cite{skorokhod1961}
ERROR: Missing BibTeX entry for \cite{tompson1990}
```

Ghi chú: `build_latex.py` và `check_citations.py` đều yêu cầu các khóa `\cite{...}` phải có mặt trong `literature/references.bib`, trong khi bài gốc dùng `\begin{thebibliography}{00}` nội tuyến.

3. Chạy `~/.venv/bin/python shared/scripts/build_latex.py --paper papers/2026-stochastic-darcy-reflected-sdes` sau khi tách `.bib` (exit code 1):
```
Pass 1 failed:
  ! LaTeX Error: File `elsarticle.cls' not found.
  ! Emergency stop.
  !  ==> Fatal error occurred, no output PDF file produced!
```
Thời gian ước lượng Giai đoạn 2: ~1 phút (tách `.bib`, chạy `build_latex.py`, `check_citations.py`, `verify_bib.py` mất 35s).
