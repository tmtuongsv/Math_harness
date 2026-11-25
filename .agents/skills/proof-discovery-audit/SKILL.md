---
name: proof-discovery-audit
description: >-
  Develops and stress-tests probability proofs via lemma decomposition, SymPy
  symbolic verification, Python counterexample hunting, and measure-theoretic
  rigor checklists. Use when proving new theorems, checking inequalities, or
  debugging suspected proof gaps.
---

# Proof Discovery and Mathematical Audit

Stress-test mathematical claims computationally and logically before formalizing in Lean or writing final LaTeX.

## Workflow

1. **Decompose into lemmas:** Record the dependency DAG (`MainTheorem` <- `Lemma 1`, `Lemma 2`, ...) in `papers/<slug>/docs/proof_map.md` and assign each item a Lean tier target (`1`, `2`, or `3`).
2. **Symbolic verification (Python):** Write a script in `papers/<slug>/code/python/` and execute with `~/.venv/bin/python` using `sympy` and `mpmath` to verify algebraic identities, derivatives, moment-generating functions, Taylor remainders, and constants.
3. **Counterexample hunting (Python / R):** Write numerical stress tests across edge cases (degenerate laws, heavy-tailed Pareto/Cauchy laws, dependent variables, singular covariance matrices, boundary parameter regimes) to detect missing hypotheses.
4. **Measure-theoretic audit:** Check every step against [references/probability_rigor_checklist.md](./references/probability_rigor_checklist.md).
5. **Log dead ends:** Record both verified steps and failed hypotheses/counterexamples in `papers/<slug>/docs/research_log.md` so future turns do not repeat dead ends.
