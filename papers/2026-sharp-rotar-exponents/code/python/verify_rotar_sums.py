#!/usr/bin/env python3
"""Numerical verification for Theorem 3.3 (thm:k_block_es), Proposition 3.4
(prop:k_block_lower), and the nu_2 remark: multi-summand (m >= 1) and k-block
Kolmogorov upper/lower bounds under tilde_kappa_m.
"""
# claim-hash: lem:cf_ibp=4f42bdc2f029
# claim-hash: thm:k_block_es=50b2243f317d
# claim-hash: prop:k_block_lower=cd7bc0afa019
import math
import sys
import numpy as np
from scipy.integrate import quad
from scipy.stats import norm

ok = True


def check(name: str, cond: bool, info: str = "") -> None:
    global ok
    ok &= bool(cond)
    print(f"[{'PASS' if cond else 'FAIL'}] {name} {info}")


# 1. Elementary CF bound |e^{iu} - 1 - iu| <= min(u^2/2, 2|u|)
us = np.linspace(-30.0, 30.0, 60001)
lhs = np.abs(np.exp(1j * us) - 1.0 - 1j * us)
rhs = np.minimum(0.5 * us**2, 2.0 * np.abs(us))
check("Elementary CF bound |e^{iu}-1-iu| <= min(u^2/2, 2|u|)", np.all(lhs <= rhs + 1e-12))

# 2. Integration-by-parts CF identity on an asymmetric 3-point distribution
theta = 0.35
pts = np.array([-1.0, 0.25, 1.4])
probs = np.linalg.solve(np.array([[1.0, 1.0, 1.0], pts, pts**2]), [1.0, 0.0, theta])
assert np.all(probs > 0)
sigma = math.sqrt(theta)


def F_asym(x: float) -> float:
    return float(sum(pi for pi, xi in zip(probs, pts) if xi <= x))


def D_asym(x: float) -> float:
    return F_asym(x) - float(norm.cdf(x / sigma))


max_ibp_err = 0.0
for t in [0.4, 1.7, -2.8]:
    cf_diff = sum(pi * np.exp(1j * t * xi) for pi, xi in zip(probs, pts)) - np.exp(-0.5 * theta * t**2)
    re_val, _ = quad(lambda x: np.real(-1j * t * (np.exp(1j * t * x) - 1 - 1j * t * x) * D_asym(x)), -8, 8, points=list(pts), limit=200)
    im_val, _ = quad(lambda x: np.imag(-1j * t * (np.exp(1j * t * x) - 1 - 1j * t * x) * D_asym(x)), -8, 8, points=list(pts), limit=200)
    max_ibp_err = max(max_ibp_err, abs(cf_diff - (re_val + 1j * im_val)))
check("CF integration-by-parts identity", max_ibp_err < 1e-9, f"max_err={max_ibp_err:.2e}")

# 3. Combinatorial identity and explicit constants C_1 and C(k, c0)
C1 = 7.0 / (3.0 * math.pi) + 24.0 / (math.pi * math.sqrt(2.0 * math.pi))
check("C_1 ~ 3.7904", abs(C1 - 3.790418) < 1e-4, f"C1={C1:.6f}")


def C_k_c0(k: int, c0: float) -> float:
    if k == 1:
        return C1
    comb_sum = sum(math.comb(k, r) * (2 ** (r - 1)) for r in range(1, k))
    assert comb_sum == (3**k - 2**k - 1) // 2
    gauss_part = 1.0 / (math.sqrt(2.0 * math.pi) * (c0 ** 1.5)) + 4.0 / (math.pi * c0)
    tail_part = (2.0 / (math.pi * (k**k))) * (1.0 / (6.0 * k) + (2 ** (2 * k - 1)) / (2.0 * k))
    return comb_sum * gauss_part + tail_part + 24.0 / (math.pi * math.sqrt(2.0 * math.pi))


# 4. Direct test of Theorem 3.3(i) and (ii) on i.i.d. Rademacher sums (m = 4, 16, 64)
# For Rademacher X_j in {-1, +1}: B_m = sqrt(m), theta_j = 1/m, Y_j = X_j/sqrt(m).
def tilde_kappa_rademacher(m: int) -> float:
    s = math.sqrt(m)
    # By symmetry of Rademacher and Phi: 2 * int_0^infty ...
    def abs_diff(u: float) -> float:
        F_u = 0.5 if u < 1.0 else 1.0
        return abs(F_u - float(norm.cdf(u)))

    inner, _ = quad(lambda u: u * u * abs_diff(u), 0.0, s, points=[1.0], limit=200)
    outer, _ = quad(lambda u: u * abs_diff(u), s, s + 12.0, limit=200)
    return 2.0 * (inner / s + outer)


def kolmogorov_rademacher(m: int) -> float:
    # Exact binomial CDF of S_m / sqrt(m) = (2K - m) / sqrt(m), K ~ Bin(m, 1/2)
    s = math.sqrt(m)
    probs_k = np.array([math.comb(m, r) * (0.5**m) for r in range(m + 1)])
    cdf = np.cumsum(probs_k)
    xs = (2.0 * np.arange(m + 1) - m) / s
    phis = norm.cdf(xs)
    prev_cdf = np.concatenate([[0.0], cdf[:-1]])
    return float(max(np.max(np.abs(cdf - phis)), np.max(np.abs(prev_cdf - phis))))


max_ratio_k1 = 0.0
max_ratio_k2 = 0.0
for m in [4, 16, 64]:
    tk = tilde_kappa_rademacher(m)
    dk = kolmogorov_rademacher(m)
    b1 = C1 * (tk ** 0.25)
    b2 = C_k_c0(2, 0.5) * (tk ** (2.0 / 7.0))
    max_ratio_k1 = max(max_ratio_k1, dk / b1)
    max_ratio_k2 = max(max_ratio_k2, dk / b2)
check("Theorem 3.3(i) on i.i.d. Rademacher m=4,16,64", max_ratio_k1 <= 1.0, f"max_ratio={max_ratio_k1:.4f}")
check("Theorem 3.3(ii) (k=2, c0=1/2) on Rademacher", max_ratio_k2 <= 1.0, f"max_ratio={max_ratio_k2:.4f}")

# 5. Non-Feller 2-block array: block 1 is Y_r (r=0.05), block 2 is N(0, 1) (equal variance 1/2 each)
# Here theta_1 = theta_2 = 1/2, k=2, c0=1/2. S_2/B_2 = (Y_r + Z')/sqrt(2) has smooth CDF!
r = 0.05
p0 = float(2.0 * norm.cdf(2.0 * r) - 1.0)
m2_in, _ = quad(lambda x: x * x * norm.pdf(x), -2.0 * r, 2.0 * r)
sigma_r = math.sqrt(m2_in / p0)


def F_Yr(u: float) -> float:
    if u < -2.0 * r:
        return float(norm.cdf(u))
    if u < -sigma_r:
        return float(norm.cdf(-2.0 * r))
    if u < sigma_r:
        return 0.5
    if u < 2.0 * r:
        return float(norm.cdf(2.0 * r))
    return float(norm.cdf(u))


# tilde_kappa_2 = (1/2)^(3/2) * kappa_1(Y_r) since 2r < sqrt(2) and Z' has 0 discrepancy
k1_Yr, _ = quad(lambda u: u * u * abs(F_Yr(u) - float(norm.cdf(u))), -2.0 * r, 2.0 * r, points=[-sigma_r, sigma_r], limit=200)
tk_nf = (0.5 ** 1.5) * k1_Yr
# Exact CDF of (Y_r + Z')/sqrt(2) minus Phi(x) via Gaussian convolution of F_Yr - Phi
xs_grid = np.linspace(-3.0, 3.0, 121)
dk_nf = 0.0
for x in xs_grid:
    # P((Y_r + Z')/sqrt(2) <= x) - Phi(x) = E[Phi(sqrt(2)*x - Y_r) - Phi(sqrt(2)*x - Z)]
    # = int_{-2r}^{2r} (F_Yr(u) - Phi(u)) * norm.pdf(sqrt(2)*x - u) du
    val, _ = quad(lambda u: (F_Yr(u) - float(norm.cdf(u))) * float(norm.pdf(math.sqrt(2.0) * x - u)), -2.0 * r, 2.0 * r, points=[-sigma_r, sigma_r], limit=100)
    dk_nf = max(dk_nf, abs(val))
b_nf = C_k_c0(2, 0.5) * (tk_nf ** (2.0 / 7.0))
check("Theorem 3.3(ii) on non-Feller 2-block (Y_0.05 + Z')/sqrt(2)", dk_nf <= b_nf, f"Delta={dk_nf:.3e}, bound={b_nf:.3e}")

# 6. Proposition 3.4(i) & (ii): k-block atomic lower bound (Y_r^{otimes k}) and Rademacher ceiling
phi0 = float(norm.pdf(0.0))
phi_star = float(norm.pdf(0.4))
C_kappa = (64.0 / 3.0) * phi0
prop_i_ok = True
for k in [1, 2, 3, 4, 5]:
    for eta in [1e-4, 1e-2, 0.1, 1.0]:
        r_eta = min(0.2, (eta * math.sqrt(k) / C_kappa) ** 0.25)
        p0_e = float(2.0 * norm.cdf(2.0 * r_eta) - 1.0)
        m2_e, _ = quad(lambda x: x * x * norm.pdf(x), -2.0 * r_eta, 2.0 * r_eta)
        sig_e = math.sqrt(m2_e / p0_e)

        def F_Yr_e(u: float, rr: float = r_eta, ss: float = sig_e) -> float:
            if u < -2.0 * rr:
                return float(norm.cdf(u))
            if u < -ss:
                return float(norm.cdf(-2.0 * rr))
            if u < ss:
                return 0.5
            if u < 2.0 * rr:
                return float(norm.cdf(2.0 * rr))
            return float(norm.cdf(u))

        k1_e, _ = quad(lambda u: u * u * abs(F_Yr_e(u) - float(norm.cdf(u))), -2.0 * r_eta, 2.0 * r_eta, points=[-sig_e, sig_e], limit=200)
        tk_e = k1_e / math.sqrt(k)
        j_mode = 0 if k % 2 == 0 else 1
        atom_lb = (p0_e ** k) * math.comb(k, (k + j_mode) // 2) * (0.5 ** k) / 2.0
        prop_lb = ((4.0 * phi_star / 5.0) ** k) * (eta ** (k / 4.0)) / (2.0 * (k + 1))
        if not (tk_e <= eta + 1e-15 and atom_lb >= prop_lb - 1e-15):
            prop_i_ok = False
check("Proposition 3.4(i) k-block atomic lower bound (k=1..5)", prop_i_ok)

# Proposition 3.4(ii): k-block Rademacher linear ceiling (Delta / tilde_kappa_m bounded below)
rad_ratios = []
for m in [12, 24, 48, 96]:
    tk_r = tilde_kappa_rademacher(m)
    dk_r = kolmogorov_rademacher(m)
    rad_ratios.append(dk_r / tk_r)
check("Proposition 3.4(ii) Rademacher linear ratio Delta/tilde_kappa_m > 0.6", min(rad_ratios) > 0.6, f"min_ratio={min(rad_ratios):.4f}")

# 7. Remark on nu_2: min_c int_0^1 (1-u)|u-c| du = (2 - sqrt(2))/6
cs = np.linspace(-0.5, 1.5, 401)
us_nu = np.linspace(0.0, 1.0, 2001)
vals_nu = [float(np.trapezoid((1.0 - us_nu) * np.abs(us_nu - c_val), us_nu)) for c_val in cs]
min_nu = min(vals_nu)
exact_nu = (2.0 - math.sqrt(2.0)) / 6.0
check("Remark nu_2 triangle constant (2-sqrt(2))/6", abs(min_nu - exact_nu) < 1e-5, f"min={min_nu:.6f}, exact={exact_nu:.6f}")

assert ok, "One or more Theorem 3.3 / Proposition 3.4 numerical checks failed"
print("ALL PASS")
sys.exit(0)
