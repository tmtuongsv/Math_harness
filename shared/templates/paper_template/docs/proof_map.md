# Proof Map & Lean Verification Plan — {{PAPER_TITLE}}

Lean module: `{{LEAN_MODULE}}` (`{{LEAN_MODULE_PATH}}`)  
Default paper tier: **Tier {{LEAN_TIER}}**

## Claims ledger (machine-readable)

Checked by `shared/scripts/claims_audit.py` and the Stop hook. Every `\label{thm:|lem:|prop:|cor:|conj:|claim:...}` in the manuscript needs one row.

Status tokens (comma separated): `stated`, `conjecture`, `sketch`, `proved`, `cited`, `py-checked`, `lean-t1`, `lean-t2`, `lean-t3`, `referee-reviewed`.

- Only `proved` / `lean-t3` / `cited` claims may be announced in the abstract or introduction (via `\ref{...}` or a `% claims: thm:a, lem:b` comment inside the abstract).
- `py-checked` requires an existing script in *Check script* (path relative to the paper dir); `lean-t*` requires a *Lean symbol*; `cited` requires *External sources* (BibTeX key + theorem/page).

<!-- claims-ledger:start -->
| Label | Kind | Status | Check script | Lean symbol | External sources | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `thm:main` | theorem | stated | — | — | — | |
<!-- claims-ledger:end -->

## Detailed proof map (human-readable)

| Result ID | LaTeX Label | Short Statement | Lean Tier Target (1/2/3) | Lean File / Symbol | Status | Notes / Mathlib Gaps |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `Theorem 1` | `thm:main` | Main theorem | Tier {{LEAN_TIER}} | `Statements.lean` | Pending | — |
| `Lemma 1` | `lem:core` | Core technical lemma | Tier 2 | `CoreLemmas.lean` | Pending | — |
