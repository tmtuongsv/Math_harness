"""Numerical verification for Proposition 3.2 (prop:proximity_separation):
exact Tonelli identity for the tail-sum replacement R_m^sum(eps), two-sided
3/8-to-1/2 Lindeberg equivalence, and strict non-Feller separation on Example 3.12.

# claim-hash: prop:proximity_separation=6612228fa8b8
"""

from __future__ import annotations

import numpy as np
from scipy import integrate, stats


def verify_tonelli_and_lindeberg_bounds() -> None:
    """Verify exact tail-sum Tonelli identity and 3/8 .. 1/2 bounds."""
    d = 0.25
    s = np.sqrt(1.0 - d**2)

    def cdf_y(u: float) -> float:
        return 0.5 * stats.norm.cdf((u - d) / s) + 0.5 * stats.norm.cdf((u + d) / s)

    for a in (0.1, 0.5, 1.0, 2.0):
        lhs_pos, _ = integrate.quad(lambda u: u * (1.0 - cdf_y(u)), a, np.inf)
        lhs_neg, _ = integrate.quad(lambda u: (-u) * cdf_y(u), -np.inf, -a)
        lhs = lhs_pos + lhs_neg

        z1, z2 = (-a - d) / s, (a - d) / s
        rhs = (
            integrate.quad(lambda z: 0.5 * ((s * z + d) ** 2 - a**2) * stats.norm.pdf(z), -np.inf, z1)[0]
            + integrate.quad(lambda z: 0.5 * ((s * z + d) ** 2 - a**2) * stats.norm.pdf(z), z2, np.inf)[0]
        )
        assert abs(lhs - rhs) < 1e-12, f"Tonelli mismatch at a={a}: {lhs} vs {rhs}"

        z1_2a, z2_2a = (-2.0 * a - d) / s, (2.0 * a - d) / s
        low = (
            integrate.quad(lambda z: 0.375 * (s * z + d) ** 2 * stats.norm.pdf(z), -np.inf, z1_2a)[0]
            + integrate.quad(lambda z: 0.375 * (s * z + d) ** 2 * stats.norm.pdf(z), z2_2a, np.inf)[0]
        )
        high = (
            integrate.quad(lambda z: 0.5 * (s * z + d) ** 2 * stats.norm.pdf(z), -np.inf, z1)[0]
            + integrate.quad(lambda z: 0.5 * (s * z + d) ** 2 * stats.norm.pdf(z), z2, np.inf)[0]
        )
        assert low <= lhs + 1e-12 and lhs <= high + 1e-12, f"Bound failure at a={a}"


def verify_nonfeller_separation() -> None:
    """Verify Proposition 3.2(b) on Example 3.12."""
    eps = 0.5
    t = np.sqrt(2.0) * eps
    lim_l = 2.0 * integrate.quad(lambda z: 0.5 * z**2 * stats.norm.pdf(z), t, np.inf)[0]
    lim_rsum = 2.0 * integrate.quad(lambda z: 0.5 * (z**2 - 2.0 * eps**2) * stats.norm.pdf(z), t, np.inf)[0]
    assert lim_l > 0.45 and lim_rsum > 0.33

    m = 20
    bm = np.sqrt(2.0 ** (m - 1))
    rm_eps = 0.0
    rsum_eps = 0.0
    lm_eps = 0.0
    lm_star_eps = 0.0
    lm_2eps = 0.0
    lm_star_2eps = 0.0

    for j in range(1, m + 1):
        sig = 1.0 if j == 1 else np.sqrt(2.0 ** (j - 2))
        dj = 1.0 / (2.0 * j)
        sj = np.sqrt(1.0 - dj**2)
        thr = eps * bm / sig
        thr2 = 2.0 * thr
        w = sig**2 / bm**2

        def fj(v: float, dj: float = dj, sj: float = sj) -> float:
            return 0.5 * stats.norm.cdf((v - dj) / sj) + 0.5 * stats.norm.cdf((v + dj) / sj)

        r_j, _ = integrate.quad(lambda v: 2.0 * v * abs(fj(v) - stats.norm.cdf(v)), thr, np.inf)
        s_j, _ = integrate.quad(lambda v: 2.0 * v * ((1.0 - fj(v)) + (1.0 - stats.norm.cdf(v))), thr, np.inf)
        z1, z2 = (-thr - dj) / sj, (thr - dj) / sj
        l_j = (
            integrate.quad(lambda z: (sj * z + dj) ** 2 * stats.norm.pdf(z), -np.inf, z1)[0]
            + integrate.quad(lambda z: (sj * z + dj) ** 2 * stats.norm.pdf(z), z2, np.inf)[0]
        )
        l_star_j = 2.0 * integrate.quad(lambda z: z**2 * stats.norm.pdf(z), thr, np.inf)[0]

        z1_2, z2_2 = (-thr2 - dj) / sj, (thr2 - dj) / sj
        l_2j = (
            integrate.quad(lambda z: (sj * z + dj) ** 2 * stats.norm.pdf(z), -np.inf, z1_2)[0]
            + integrate.quad(lambda z: (sj * z + dj) ** 2 * stats.norm.pdf(z), z2_2, np.inf)[0]
        )
        l_star_2j = 2.0 * integrate.quad(lambda z: z**2 * stats.norm.pdf(z), thr2, np.inf)[0]

        rm_eps += w * r_j
        rsum_eps += w * s_j
        lm_eps += w * l_j
        lm_star_eps += w * l_star_j
        lm_2eps += w * l_2j
        lm_star_2eps += w * l_star_2j

    assert rm_eps <= rsum_eps + 1e-12
    assert 0.375 * (lm_2eps + lm_star_2eps) <= rsum_eps + 1e-10
    assert rsum_eps <= 0.5 * (lm_eps + lm_star_eps) + 1e-10
    assert lm_eps > lim_l and rsum_eps > lim_rsum
    assert rm_eps < 1e-6


if __name__ == "__main__":
    verify_tonelli_and_lindeberg_bounds()
    verify_nonfeller_separation()
    print("Proposition 3.2 (prop:proximity_separation) verified cleanly.")
