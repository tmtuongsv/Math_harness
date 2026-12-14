# Hypotheses, Non-Vacuity & Ablation — {{PAPER_TITLE}}

Checked by `shared/scripts/claims_audit.py` (warnings in normal mode; errors under `--strict` / `release_gate.py` for claims in the abstract `% claims:` or with `lean-t3`).

- **Table A (Non-vacuity):** Evidence must be `lean:<named_theorem>` (named `theorem nonvac_*`, not anonymous `example`), `py:<path/to/script.py>` (checked via `run_py_check.py`), or `n/a:<reason >= 20 chars>`.
- **Table B (Hypothesis ablation):** One row per `(Claim, Hypothesis)` pair referenced in the claim statement (`\ref{ass:*}`, `hyp:*`, `cond:*`, `assump:*`, or `inline:<name>`). `Verdict` is `needed` (with `py:`, `lean:`, or `cite:<bibkey>`), `redundant` (with `Decision` = `drop` or `keep:<reason >= 20 chars>`), or `unknown`.
- Populate `Statement hash` and `Context hash` with `shared/scripts/claims_audit.py --paper <slug> --sync-hashes`.

## Table A — Non-Vacuity

<!-- nonvacuity:start -->
| Claim | Statement hash | Context hash | Evidence | Notes |
| :--- | :--- | :--- | :--- | :--- |
| — | — | — | — | — |
<!-- nonvacuity:end -->

## Table B — Hypothesis Ablation

<!-- ablation:start -->
| Claim | Hypothesis | Statement hash | Context hash | Verdict | Evidence | Decision | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| — | — | — | — | — | — | — | — |
<!-- ablation:end -->
