---
name: referee-revision-response
description: >-
  Guides structured revision rounds after receiving real journal referee
  reports: parses comments into tracked action items, verifies mathematical
  fixes and audits, and drafts a polite, exact point-by-point response letter.
  Use when revising a submitted manuscript or writing a rebuttal/response letter.
---

# Journal Referee Revision & Point-by-Point Response

Handle real journal revision rounds systematically so no comment is missed and every claim in the response letter matches the revised manuscript.

## Workflow

1. **Archive & parse the referee reports:**
   - Save the anonymized report text (or summary) in `papers/<slug>/docs/journal_referee_round<N>.md`.
   - Break every report into numbered items (`R1-1`, `R1-2`, ..., `R2-1`, ...) classified as `Major`, `Minor`, `Question`, or `Typo`.
2. **Triage with the user before editing:**
   - For any `Major` mathematical objection, ambiguous request, or point where you disagree with a referee, present the mathematical options clearly in Vietnamese and get user confirmation before rewriting proofs.
3. **Implement & re-verify every change:**
   - Update `manuscript/`, `docs/notation.md`, `docs/proof_map.md` (claims ledger), `docs/lit_matrix.md` (attribution ledger), and `~/lean_workspace/Papers/<Module>/` (if any Lean-verified statement changed).
   - Run the full verification suite:
     ```bash
     ~/.venv/bin/python shared/scripts/build_latex.py --paper "<slug>"
     ~/.venv/bin/python shared/scripts/lean_audit.py --paper "<slug>" --build
     ~/.venv/bin/python shared/scripts/claims_audit.py --paper "<slug>"
     ~/.venv/bin/python shared/scripts/attribution_audit.py --paper "<slug>"
     ~/.venv/bin/python shared/scripts/verify_bib.py --paper "<slug>"
     ~/.venv/bin/python shared/scripts/notation_audit.py --paper "<slug>"
     ```
4. **Draft the Point-by-Point Response Letter (`docs/response_to_referees_round<N>.md`):**
   - Open with a brief, courteous cover note to the Editor summarizing the main changes.
   - Address every numbered item in order using a consistent structure:
     - **Referee comment (`R1-k`):** concise verbatim quote or faithful summary.
     - **Response:** direct, respectful, mathematically precise answer (if declining a suggestion, give a concrete mathematical reason without defensiveness).
     - **Changes made:** exact file/section/theorem/equation/page location in the revised manuscript (and brief quoted excerpt if helpful).
   - Never claim a change was made unless you verified it in the compiled PDF.
5. **Log & commit:** Record the revision round in `docs/research_log.md` and commit the revised state locally before exporting the revised bundle to `/mnt/data/publicPapers/`.
