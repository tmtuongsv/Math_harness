"""Symbolic and numerical audit for Random Rotar CLT via Trotter operator."""

from __future__ import annotations

import math
import numpy as np
import sympy as sp
from scipy import integrate, optimize, stats


def verify_cutoff_polynomials() -> dict[str, float]:
    """Compute exact L_infinity derivative norms for C^2 (deg 5) and C^3 (deg 7) cutoffs."""
    u = sp.Symbol("u", real=True)

    # Degree-5 polynomial: psi5(0)=1, psi5(1)=0, psi5'(0)=psi5'(1)=0, psi5''(0)=psi5''(1)=0
    psi5 = 1 - 10 * u**3 + 15 * u**4 - 6 * u**5
    assert psi5.subs(u, 0) == 1 and psi5.subs(u, 1) == 0
    assert sp.diff(psi5, u).subs(u, 0) == 0 and sp.diff(psi5, u).subs(u, 1) == 0
    assert sp.diff(psi5, u, 2).subs(u, 0) == 0 and sp.diff(psi5, u, 2).subs(u, 1) == 0

    d1_5 = sp.lambdify(u, sp.Abs(sp.diff(psi5, u)), "numpy")
    d2_5 = sp.lambdify(u, sp.Abs(sp.diff(psi5, u, 2)), "numpy")
    d3_5 = sp.lambdify(u, sp.Abs(sp.diff(psi5, u, 3)), "numpy")

    # Degree-7 polynomial: derivatives up to order 3 vanish at 0 and 1 -> psi7 in C_B^3(R)
    coeffs = sp.symbols("a4 a5 a6 a7")
    psi7_expr = 1 + coeffs[0] * u**4 + coeffs[1] * u**5 + coeffs[2] * u**6 + coeffs[3] * u**7
    eqs = [
        psi7_expr.subs(u, 1),
        sp.diff(psi7_expr, u).subs(u, 1),
        sp.diff(psi7_expr, u, 2).subs(u, 1),
        sp.diff(psi7_expr, u, 3).subs(u, 1),
    ]
    sol = sp.solve(eqs, coeffs)
    psi7 = psi7_expr.subs(sol)
    print("Degree-7 C^3 cutoff:", sp.factor(psi7 - 1))

    d1_7 = sp.lambdify(u, sp.Abs(sp.diff(psi7, u)), "numpy")
    d2_7 = sp.lambdify(u, sp.Abs(sp.diff(psi7, u, 2)), "numpy")
    d3_7 = sp.lambdify(u, sp.Abs(sp.diff(psi7, u, 3)), "numpy")

    grid = np.linspace(0.0, 1.0, 20001)
    norms = {
        "psi5_d1": float(np.max(d1_5(grid))),
        "psi5_d2": float(np.max(d2_5(grid))),
        "psi5_d3_lip": float(np.max(d3_5(grid))),
        "psi7_d1": float(np.max(d1_7(grid))),
        "psi7_d2": float(np.max(d2_7(grid))),
        "psi7_d3": float(np.max(d3_7(grid))),
    }
    print("Exact cutoff norms:", {k: round(v, 6) for k, v in norms.items()})
    return norms


def verify_rotr_global_bound() -> None:
    """Verify int |u| |F(u) - Phi_sigma(u)| du <= sigma^2 on asymmetric non-Gaussian laws."""
    # Example 1: shifted asymmetric exponential (mean 0, var 1): X = E - 1, E ~ Exp(1)
    def integrand_exp(u: float) -> float:
        f_val = 0.0 if u < -1.0 else 1.0 - math.exp(-(u + 1.0))
        return abs(u) * abs(f_val - stats.norm.cdf(u))

    val_exp, _ = integrate.quad(integrand_exp, -15.0, 20.0, limit=200)
    print(f"Exp(1)-1 (var=1): int |u||F-Phi| du = {val_exp:.6f} <= 1.0")
    assert val_exp <= 1.0 + 1e-6

    # Example 2: heavy-tailed Student-t(df=3) scaled to var=1: T / sqrt(3)
    scale = math.sqrt(3.0)

    def integrand_t3(u: float) -> float:
        return abs(u) * abs(stats.t.cdf(u * scale, df=3) - stats.norm.cdf(u))

    val_t3, _ = integrate.quad(integrand_t3, -50.0, 50.0, limit=300)
    print(f"t(3)/sqrt(3) (var=1, E|X|^3=inf): int |u||F-Phi| du = {val_t3:.6f} <= 1.0")
    assert val_t3 <= 1.0 + 1e-4


def verify_nonclassical_random_rotar_example(norms: dict[str, float]) -> None:
    """Stress-test non-Feller, non-Lindeberg random sum satisfying Random Rotar condition."""
    # Sequence: sigma_1^2 = 1, sigma_j^2 = 2^(j-2) for j >= 2 -> B_m^2 = 2^(m-1)
    # X_j = sigma_j * (sqrt(1 - delta_j^2) * Z_j + delta_j * R_j), delta_j = 0.5 / j
    # Note: Feller ratio max_{1<=j<=m} sigma_j^2 / B_m^2 = 0.5 for all m >= 2!
    def unit_rotar_l1(delta: float) -> float:
        s = math.sqrt(1.0 - delta**2)

        def f_mix(v: float) -> float:
            return 0.5 * stats.norm.cdf((v - delta) / s) + 0.5 * stats.norm.cdf((v + delta) / s)

        res, _ = integrate.quad(lambda v: abs(v) * abs(f_mix(v) - stats.norm.cdf(v)), -10.0, 10.0, limit=200)
        return float(res)

    print("\nUnit Rotar L1 integral int |v||F_{X/sigma}(v) - Phi(v)| dv vs delta:")
    for d in [0.5, 0.25, 0.1, 0.05]:
        print(f"  delta={d:.2f} -> I(delta)={unit_rotar_l1(d):.6f} (ratio I/delta^2 = {unit_rotar_l1(d)/d**2:.4f})")

    # Compute kappa_m for m = 2..18
    m_max = 18
    deltas = [0.5 / j for j in range(1, m_max + 1)]
    unit_ints = [unit_rotar_l1(d) for d in deltas]
    sigmas2 = [1.0] + [float(2 ** (j - 2)) for j in range(2, m_max + 1)]

    print("\nNon-random kappa_m (with Feller ratio = 0.5 for all m >= 2):")
    for m in [2, 4, 6, 8, 10, 12, 15, 18]:
        B_m2 = sum(sigmas2[:m])
        # Upper bound kappa_m <= (1/B_m^2) * sum_{j=1}^m sigma_j^2 * unit_ints[j-1]
        kappa_ub = sum(sigmas2[j] * unit_ints[j] for j in range(m)) / B_m2
        feller_ratio = max(sigmas2[:m]) / B_m2
        print(f"  m={m:2d} | B_m^2={B_m2:8.1f} | Feller={feller_ratio:.3f} | kappa_m_ub={kappa_ub:.6f}")

    # Monte Carlo check for random index nu_n ~ n + Poisson(n)
    rng = np.random.default_rng(12345)
    n_mc = 40000
    for n in [4, 8, 12]:
        nu = n + rng.poisson(n, size=n_mc)
        # Simulate S_{nu} / B_{nu}
        # Vectorized up to max(nu)
        max_k = int(np.max(nu))
        d_arr = np.array([0.5 / j for j in range(1, max_k + 1)])
        s2_arr = np.array([1.0] + [float(2 ** (j - 2)) for j in range(2, max_k + 1)])
        b2_cum = np.cumsum(s2_arr)
        sd_arr = np.sqrt(s2_arr)

        # Sample X_{i, j} for i=1..n_mc, j=1..max_k
        z = rng.standard_normal((n_mc, max_k))
        r = rng.choice([-1.0, 1.0], size=(n_mc, max_k))
        x = sd_arr * (np.sqrt(1.0 - d_arr**2) * z + d_arr * r)
        # Mask j <= nu
        mask = (np.arange(1, max_k + 1)[None, :] <= nu[:, None])
        s_nu = np.sum(x * mask, axis=1)
        b_nu = np.sqrt(b2_cum[nu - 1])
        w = s_nu / b_nu

        # Empirical Kolmogorov distance to N(0,1)
        w_sorted = np.sort(w)
        ecdf = np.arange(1, n_mc + 1) / n_mc
        ncdf = stats.norm.cdf(w_sorted)
        ks_dist = float(np.max(np.abs(ecdf - ncdf)))

        # Compute E[kappa_ub(nu)]
        unit_full = np.array([unit_rotar_l1(0.5 / j) for j in range(1, max_k + 1)])
        kappa_ub_per_m = np.cumsum(s2_arr * unit_full) / b2_cum
        mean_kappa_ub = float(np.mean(kappa_ub_per_m[nu - 1]))
        print(f"  Random sum (n={n:2d}, E[nu]={2*n:2d}): KS_emp={ks_dist:.5f}, E[kappa_ub]={mean_kappa_ub:.6f}")


if __name__ == "__main__":
    norms = verify_cutoff_polynomials()
    verify_rotr_global_bound()
    verify_nonclassical_random_rotar_example(norms)
