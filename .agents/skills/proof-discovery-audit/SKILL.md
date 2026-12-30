---
name: proof-discovery-audit
description: >-
  Develops and stress-tests probability, functional-inequality, and PDE proofs
  via lemma decomposition, SymPy / exact / interval-arithmetic verification,
  adversarial optimization and property-based counterexample hunting, and
  domain-specific rigor checklists. Use when proving new theorems, checking
  inequalities, or debugging suspected proof gaps.
---

# Proof Discovery and Mathematical Audit

Stress-test mathematical claims computationally and logically before formalizing in Lean or writing final LaTeX.

## Workflow

1. **Decompose into lemmas:** Record the dependency DAG (`MainTheorem` <- `Lemma 1`, `Lemma 2`, ...) in `papers/<slug>/docs/proof_map.md` (including its machine-readable claims ledger) and assign each item a Lean tier target (`1`, `2`, or `3`).
2. **Exact & interval-arithmetic verification (Python):** Write a script in `papers/<slug>/code/python/` and execute with `~/.venv/bin/python`:
   - Use `sympy` and `fractions.Fraction` for exact algebraic identities, derivatives, Taylor remainders, and rational constants.
   - Use `mpmath.iv` (interval arithmetic) whenever claiming an explicit numerical constant (e.g. $C \le 4.12$) so rounding errors cannot invalidate the bound. **Always pass constants as strings (`iv.mpf('4.12')`) or `Fraction`, never binary float literals (`iv.mpf(0.1)`),** and never mix `numpy`/`float64` inside interval expressions. Explicitly declare whether the check is `point` (evaluating a closed constant) or `global` (box subdivision / branch-and-bound over a domain).
   - **Rule:** Every explicit numerical constant in a theorem or proposition must have a dedicated check script in `code/python/` linked in the `Check script` column of the claims ledger (`docs/proof_map.md`). The script must have a reachable non-constant `assert`/`raise`/non-zero `exit` (verified via AST) and pin `# claim-hash: <label>=<hash>`; then run it with `~/.venv/bin/python shared/scripts/run_py_check.py --paper <slug> --script code/python/<file>.py` so the passing run, interpreter/venv, package versions, and stdout tail are recorded against its content hash.
3. **Adversarial counterexample hunting (not just random sampling):**
   - **Adversarial optimization:** Frame each inequality $\mathrm{LHS}(x) \le C \cdot \mathrm{RHS}(x)$ as maximizing the ratio $\mathrm{LHS}(x)/\mathrm{RHS}(x)$ using `scipy.optimize.differential_evolution` (with fixed `seed=` / `derandomize=True`) or `minimize` over domain-appropriate parameterized families:
     - *Probability / statistics:* atomic 2–5 point mixtures, skewed atoms, near-degenerate variances, heavy-tailed Student-$t$/Pareto, dependent couplings.
     - *Functional inequalities / PDE (Hardy, Sobolev, Rellich, CKN, weighted $L^p$):* truncated power profiles $r^\beta \eta_\varepsilon(r)$, Talenti/Aubin bubbles, radial piecewise-linear or B-spline / Fourier–Chebyshev test functions, non-radial angular perturbations, and bump sequences concentrating near singularities ($0$), infinity ($\infty$), or the boundary $\partial\Omega$.
     Print and record: `seed`, `evaluations`, `max_ratio`, `min_margin`, `optimizer_point`, and `boundary_hit` (whether the maximum sits on the box boundary). Certify any candidate counterexample with high-precision `mpmath` / `mpmath.iv` before reporting it as real.
   - **Property-based testing:** Use `hypothesis` (if installed in `~/.venv`, or install via `pip install hypothesis`) to shrink failing discrete distributions, random-index sequences, or discrete/piecewise test profiles to minimal counterexamples.
   - **Boundary regimes:** Explicitly probe degenerate laws, non-Feller geometric variance growth ($B_{m+1}^2 / B_m^2 \to c > 1$), singular covariance matrices, and stopping times (probability); or critical exponents ($p \to 1^+$, $p \to \infty$, $p = N$, $\alpha \to 1 - N/p$), $N = 1$ vs. $N \ge 2$, and scaling/dilation limits (inequalities & PDE).
4. **Non-vacuity & hypothesis ablation (`docs/hypotheses.md`):**
   - **Non-vacuity (Table A):** For every claim in the abstract `% claims:` or `lean-t3`, construct an explicit witness satisfying all hypotheses simultaneously (`py:code/python/nonvac_<name>.py`, named `lean:<Module>.nonvac_<name>`, or `n/a:<reason >= 20 chars>`).
   - **Hypothesis ablation (Table B):** For each assumption referenced in the claim statement (`\ref{ass:*}`, `hyp:*`, `cond:*`, `assump:*`, or `inline:<name>`), either provide a counterexample when dropped (`needed` with `py:code/python/cex_<name>.py`, `lean:<symbol>`, or `cite:<bibkey>`) or mark `redundant` (`drop` or `keep:<reason >= 20 chars>`).
   - Pin `# claim-hash: <label>=<hash>` in every `py:` script, record passing runs via `run_py_check.py`, and run `claims_audit.py --paper <slug> --sync-hashes`.
5. **Domain rigor audit:** Check every step against [references/probability_rigor_checklist.md](./references/probability_rigor_checklist.md) (probability/statistics papers) or [references/analysis_inequalities_rigor_checklist.md](./references/analysis_inequalities_rigor_checklist.md) (functional inequalities / PDE papers; use both for stochastic PDEs or probabilistic inequalities).
6. **Log dead ends (structured):** Record verified steps and failed hypotheses/counterexamples in `papers/<slug>/docs/research_log.md` with structured fields so dead ends can be audited for staleness when a statement changes:
   ```yaml
   - date: YYYY-MM-DD
     claim: lem:example
     statement_hash: <12-hex hash>
     approach: <short description>
     script: code/python/cex_example.py
     seed: 12345
     result: failed | dead-end | partial
     why: <reason abandoned>
   ```
