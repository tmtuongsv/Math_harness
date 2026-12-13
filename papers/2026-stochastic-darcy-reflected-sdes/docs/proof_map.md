# Proof Map & Lean Verification Plan — Bridging Stochastic Darcy Flows and Reflected SDEs: Analytical Benchmarks, Fractional Extensions, and Dual Lagrangian--Feynman-Kac Approximations

Lean module: `Papers.Y2026StochasticDarcyReflectedSdes` (`~/lean_workspace/Papers/Y2026StochasticDarcyReflectedSdes`)  
Default paper tier: **Tier 1**

## Claims ledger (machine-readable)

Checked by `shared/scripts/claims_audit.py` and the Stop hook. Every `\label{thm:|lem:|prop:|cor:|conj:|claim:...}` in the manuscript needs one row.

Status tokens (comma separated): `stated`, `conjecture`, `sketch`, `proved`, `cited`, `py-checked`, `lean-t1`, `lean-t2`, `lean-t3`, `referee-reviewed`.

- Only `proved` / `lean-t3` / `cited` claims may be announced in the abstract or introduction (via `\ref{...}` or a `% claims: thm:a, lem:b` comment inside the abstract).
- `Statement hash` is the 12-hex SHA-256 of the normalized `.tex` claim body (populate empty hashes with `claims_audit.py --paper <slug> --sync-hashes`). Editing the theorem statement in `.tex` marks the row `STALE` until re-verified.
- `py-checked` requires an existing script in *Check script* (path relative to the paper dir) pinning `# claim-hash: <label>=<hash>`; `lean-t*` requires a *Lean symbol* (and `-- claim-hash: <label>=<hash>` in Lean); `cited` requires *External sources* (BibTeX key + theorem/page).
- Before submission, run `claims_audit.py --paper <slug> --strict` (requires `proved` claims to carry `lean-t3` or a fresh `referee-reviewed` stamp).

<!-- claims-ledger:start -->
| Label | Kind | Statement hash | Status | Check script | Lean symbol | External sources | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `thm:neumann_fk` | theorem | — | cited | — | — | `freidlin1985`, `lions1984` | Recalled representation theorem |
| `prop:darcy_1d_exact` | proposition | — | stated | — | — | — | No formal proof block in manuscript |
<!-- claims-ledger:end -->

## Detailed proof map (human-readable)

> Core inequalities and quantitative technical lemmas default to **Tier 2** (zero `sorry` in `CoreLemmas.lean`), falling back to Tier 1 only if a documented Mathlib API gap triggers the Circuit Breaker. Every `lean-t*` result must pass an independent blind **Lean-to-English back-translation** before pinning `-- claim-hash: <label>=<hash>`.

| Result ID | LaTeX Label | Short Statement | Lean Tier Target (1/2/3) | Lean File / Symbol | Back-translated? | Status | Notes / Mathlib Gaps |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `Theorem 1` | `thm:main` | Main theorem | Tier 1 | `Statements.lean` | Pending | Pending | — |
| `Lemma 1` | `lem:core` | Core inequality / technical lemma | Tier 2 | `CoreLemmas.lean` | Pending | Pending | — |
