"""Symbolic, interval-arithmetic, and adversarial-optimization check template for Bridging Stochastic Darcy Flows and Reflected SDEs: Analytical Benchmarks, Fractional Extensions, and Dual Lagrangian--Feynman-Kac Approximations.

Run with:
    ~/.venv/bin/python code/python/verify_symbolic.py

Link this script (or dedicated per-theorem scripts) in the `Check script` column of the
claims ledger in `docs/proof_map.md`.
"""

from __future__ import annotations

from fractions import Fraction

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.optimize import differential_evolution


def check_exact_algebra() -> None:
    """Exact symbolic / rational verification (SymPy + fractions.Fraction)."""
    x = sp.Symbol("x", real=True)
    assert sp.simplify(sp.sin(x) ** 2 + sp.cos(x) ** 2 - 1) == 0
    assert Fraction(1, 3) + Fraction(1, 6) == Fraction(1, 2)


def check_constant_with_interval_arithmetic() -> None:
    """Certified upper bound on a constant via mpmath.iv (no floating-point drift)."""
    mp.iv.dps = 30
    val = mp.iv.sqrt(mp.iv.mpf(2) / mp.iv.pi)
    upper = float(val.b)  # rigorous upper endpoint
    assert upper <= 0.80, f"Certified upper bound {upper} exceeded target 0.80"


def adversarial_ratio_search() -> None:
    """Adversarial counterexample search: maximize LHS(theta) / RHS(theta)."""

    def neg_ratio(theta: np.ndarray) -> float:
        # Example: for 2-point zero-mean unit-variance law with mass p at a > 0,
        # check E|X| / sqrt(E[X^2]) <= 1 (sharp at p = 0.5).
        p = float(theta[0])
        a = np.sqrt((1.0 - p) / p)
        b = -np.sqrt(p / (1.0 - p))
        lhs = p * abs(a) + (1.0 - p) * abs(b)
        rhs = 1.0
        return -(lhs / rhs)

    res = differential_evolution(neg_ratio, bounds=[(1e-4, 1.0 - 1e-4)], seed=42, tol=1e-10)
    worst_ratio = -float(res.fun)
    assert worst_ratio <= 1.0 + 1e-9, f"Counterexample found! ratio={worst_ratio} at p={res.x}"


def main() -> None:
    check_exact_algebra()
    check_constant_with_interval_arithmetic()
    adversarial_ratio_search()
    print("All template checks PASSED.")


if __name__ == "__main__":
    main()
