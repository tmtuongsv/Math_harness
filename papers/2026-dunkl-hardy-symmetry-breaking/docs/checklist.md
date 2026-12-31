# Paper Lifecycle Checklist — Sharp Symmetrization Thresholds and Concave-Envelope Characterization for Weighted Dunkl Hardy Inequalities

Managed jointly by `shared/scripts/checklist.py` (Tier 1 machine-verified snapshot) and the human author (Tier 2 signoff & submission milestones).

> Run `~/.venv/bin/python shared/scripts/checklist.py --paper 2026-dunkl-hardy-symmetry-breaking --sync` to refresh the Tier 1 snapshot below.  
> **Agents must never check off Tier 2 (`H1`–`H6`) boxes without explicit human confirmation.**

---

## Tier 1 — Machine-Verified Status (Auto-Generated)

<!-- checklist-auto:start -->
_Last synced: `2026-12-31T16:59:52+00:00` | Manuscript hash: `ec42002e898f5b2a` | Tier 1: `6/10`_

| ID | Check | Status | Details |
| :--- | :--- | :---: | :--- |
| `T1` | LaTeX build & citations | **DONE** | fresh PDF (overfull hbox: 0) |
| `T2` | Bibliography & attribution | **DONE** | bib verified; 9 attribution row(s) clean |
| `T3` | Python verification scripts | **DONE** | 1 script(s) PASS |
| `T4` | Lean 4 build & axioms | **DONE** | Papers.Y2026DunklHardySymmetryBreaking fresh (13 decls axiom-clean) |
| `T5` | Human Lean signoffs | **FAIL** | 0/4 signed |
| `T6` | Claims ledger & hypotheses (strict) | **FAIL** | 12 strict error(s): `cor:bessel_defect`: self-declared `proved` without `lean-t3` or `referee-reviewed` (run adversarial-referee / blind reconstruction before submission) |
| `T7` | Notation & metadata | **DONE** | notation clean; MSC/keywords/AI disclosure present |
| `T8` | Referee report stamp | **FAIL** | stale (8 claims changed) |
| `T9` | Multi-family referee rigor | **WARN** | only 1 model family (gemini) recorded — recommend >= 2 independent families |
| `T10` | Git milestone committed | **DONE** | clean working tree for papers/2026-dunkl-hardy-symmetry-breaking |

**Next step:** [T5] Human must run `signoff.py --paper 2026-dunkl-hardy-symmetry-breaking` in an interactive terminal
<!-- checklist-auto:end -->

---

## Tier 2 — Human Author & Submission Milestones

<!-- checklist-human:start -->
- [ ] **H1 — Author read-through:** Author personally read `manuscript/main.pdf` and verified every proof, constant, and citation by hand.
- [ ] **H2 — Target venue & formatting:** Target journal/venue chosen and formatting/page-limit rules checked. _(Notes: )_
- [ ] **H3 — Public release staged:** Ran `release_gate.py --paper 2026-dunkl-hardy-symmetry-breaking --export` to `/mnt/data/publicPapers/2026-dunkl-hardy-symmetry-breaking/` and reviewed `README.md` / `LICENSE` / `CITATION.cff`.
- [ ] **H4 — arXiv preprint:** Posted preprint on arXiv. _(arXiv ID: )_
- [ ] **H5 — Journal submission:** Submitted manuscript to journal. _(Journal / Date / ID: )_
- [ ] **H6 — Journal referee revisions:** Completed post-submission referee round(s) or marked N/A. _(Status: )_
<!-- checklist-human:end -->
