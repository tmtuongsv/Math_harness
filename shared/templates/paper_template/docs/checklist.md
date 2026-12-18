# Paper Lifecycle Checklist — {{PAPER_TITLE}}

Managed jointly by `shared/scripts/checklist.py` (Tier 1 machine-verified snapshot) and the human author (Tier 2 signoff & submission milestones).

> Run `~/.venv/bin/python shared/scripts/checklist.py --paper {{PAPER_SLUG}} --sync` to refresh the Tier 1 snapshot below.  
> **Agents must never check off Tier 2 (`H1`–`H6`) boxes without explicit human confirmation.**

---

## Tier 1 — Machine-Verified Status (Auto-Generated)

<!-- checklist-auto:start -->
_Not synced yet. Run `shared/scripts/checklist.py --paper {{PAPER_SLUG}} --sync`._
<!-- checklist-auto:end -->

---

## Tier 2 — Human Author & Submission Milestones

<!-- checklist-human:start -->
- [ ] **H1 — Author read-through:** Author personally read `manuscript/main.pdf` and verified every proof, constant, and citation by hand.
- [ ] **H2 — Target venue & formatting:** Target journal/venue chosen and formatting/page-limit rules checked. _(Notes: )_
- [ ] **H3 — Public release staged:** Ran `release_gate.py --paper {{PAPER_SLUG}} --export` to `/mnt/data/publicPapers/{{PAPER_SLUG}}/` and reviewed `README.md` / `LICENSE` / `CITATION.cff`.
- [ ] **H4 — arXiv preprint:** Posted preprint on arXiv. _(arXiv ID: )_
- [ ] **H5 — Journal submission:** Submitted manuscript to journal. _(Journal / Date / ID: )_
- [ ] **H6 — Journal referee revisions:** Completed post-submission referee round(s) or marked N/A. _(Status: )_
<!-- checklist-human:end -->
