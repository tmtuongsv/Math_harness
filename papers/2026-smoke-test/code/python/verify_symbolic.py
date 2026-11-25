"""Symbolic and numerical sanity-check template for Smoke Test: Markov Inequality and Empirical Verification."""

import numpy as np
import sympy as sp


def main() -> None:
    x = sp.Symbol("x", real=True)
    print("SymPy sanity check:", sp.simplify(sp.sin(x) ** 2 + sp.cos(x) ** 2))
    rng = np.random.default_rng(42)
    print("NumPy RNG mean sanity:", float(np.mean(rng.standard_normal(1000))))


if __name__ == "__main__":
    main()
