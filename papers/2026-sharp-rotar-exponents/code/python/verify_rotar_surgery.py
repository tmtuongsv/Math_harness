"""Numerical verification of local variance-matched surgery Y_r (k=1..4)."""
# claim-hash: thm:sharp_lower=8d85377416ea
# claim-hash: thm:k_block_es=d88c6d306706
import numpy as np
from scipy.stats import norm
from scipy.integrate import quad

def verify_yr(r: float = 0.02):
    p0 = 2.0 * norm.cdf(2.0 * r) - 1.0
    m2_inner, _ = quad(lambda x: x**2 * norm.pdf(x), -2.0 * r, 2.0 * r)
    sigma_r = np.sqrt(m2_inner / p0)
    # Check exact variance = 1
    m2_outer, _ = quad(lambda x: x**2 * norm.pdf(x), 2.0 * r, np.inf)
    total_var = p0 * sigma_r**2 + 2.0 * m2_outer
    # Compute kappa_1(Y_r) and Delta(Y_r, Z)
    def F_Y(x):
        if x < -2.0 * r:
            return norm.cdf(x)
        elif x < -sigma_r:
            return norm.cdf(-2.0 * r)
        elif x < sigma_r:
            return norm.cdf(-2.0 * r) + 0.5 * p0
        elif x < 2.0 * r:
            return norm.cdf(-2.0 * r) + p0
        else:
            return norm.cdf(x)

    kappa_1, _ = quad(lambda x: x**2 * abs(F_Y(x) - norm.cdf(x)), -2.0 * r, 2.0 * r)
    w1, _ = quad(lambda x: abs(F_Y(x) - norm.cdf(x)), -2.0 * r, 2.0 * r)
    delta = max(abs(F_Y(sigma_r - 1e-12) - norm.cdf(sigma_r)),
                abs(F_Y(-sigma_r + 1e-12) - norm.cdf(-sigma_r)))
    print(f"r={r}: Var(Y_r)={total_var:.8f}, sigma_r/r={sigma_r/r:.4f}, "
          f"kappa_1={kappa_1:.3e}, Delta/k1^(1/4)={delta/kappa_1**0.25:.4f}, "
          f"W1/k1^(1/2)={w1/kappa_1**0.5:.4f}")
    assert abs(total_var - 1.0) < 1e-10, f"Unit variance failed: {total_var}"
    assert abs(sigma_r / r - np.sqrt(4.0 / 3.0)) < 1e-2, f"Unexpected sigma_r/r: {sigma_r/r}"
    assert kappa_1 > 0.0, f"Non-positive kappa_1: {kappa_1}"
    assert delta / (kappa_1 ** 0.25) > 0.45, f"Kolmogorov ratio too small: {delta / kappa_1**0.25}"
    assert w1 / (kappa_1 ** 0.5) > 0.80, f"Wasserstein ratio too small: {w1 / kappa_1**0.5}"

if __name__ == "__main__":
    for r_val in [0.05, 0.02]:
        verify_yr(r_val)
