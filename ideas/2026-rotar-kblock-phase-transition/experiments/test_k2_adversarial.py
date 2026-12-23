"""
Adversarial follow-up stress test for k=2:
1. Cross-location surgery: Y1 surgered at 0 (width r1, k21 ~ r1^4) + Y2 surgered at a2=0.8 (width d2, k22 ~ d2^2).
   Tests the critical regime d2 ~ r1^2 where p2 * r1^2 ~ ktilde_2!
2. W_1 scaling exponent for k=2: check W_1(S_2, Z) / ktilde_2^{3/4} across Y_r and adversarial pairs!
3. Direct optimization (Nelder-Mead restarts) maximizing Delta/ktilde^{1/2}, ||R2||/(k1*k2)^{1/4}, k1(S)/ktilde, W1/ktilde^{3/4}.
"""

import numpy as np
from scipy.special import ndtr
from scipy.integrate import quad
from scipy.optimize import minimize

SQRT2PI = np.sqrt(2.0 * np.pi)
def phi(x): return np.exp(-0.5 * x * x) / SQRT2PI
def Phi(x): return ndtr(x)

def shifted_surgery_params(a, d):
    """
    Replace Z on [a-d, a+d] (and symmetrically [-a-d, -a+d] to preserve mean 0!)
    by atoms at +-s with matching conditional second moment!
    Actually, let's do symmetric surgery on [-a-d, -a+d] U [a-d, a+d] (requires a > d > 0).
    """
    p_one = Phi(a + d) - Phi(a - d)
    # int_{a-d}^{a+d} x^2 phi(x) dx = [-x phi(x)]_{a-d}^{a+d} + (Phi(a+d) - Phi(a-d))
    m2_one = (-(a + d) * phi(a + d) + (a - d) * phi(a - d)) + p_one
    s = np.sqrt(m2_one / p_one)
    # Note mean of symmetric replacement is 0, variance is exactly 1!
    return p_one, s

def test_cross_location(r1, a2, d2, theta1=0.5):
    theta2 = 1.0 - theta1
    s1, s2 = np.sqrt(theta1), np.sqrt(theta2)

    # Y1: surgery at 0 with half-width 2*r1
    p1 = 2.0 * Phi(2.0 * r1) - 1.0
    sr1 = np.sqrt((p1 - 4.0 * r1 * phi(2.0 * r1)) / p1)
    a1_sc, sig1 = 2.0 * r1 * s1, sr1 * s1

    # Y2: symmetric surgery on [a2-d2, a2+d2] and [-a2-d2, -a2+d2]
    p2_one, sr2 = shifted_surgery_params(a2, d2)
    lo2, hi2, sig2 = (a2 - d2) * s2, (a2 + d2) * s2, sr2 * s2

    # Compute k21 and k22
    def D1(x):
        if abs(x) >= a1_sc: return 0.0
        fy = Phi(-2.0 * r1) if x < -sig1 else (0.5 if x < sig1 else Phi(2.0 * r1))
        return fy - Phi(x / s1)

    def D2(x):
        ax = abs(x)
        if ax <= lo2 or ax >= hi2: return 0.0
        if x > 0:
            fy = Phi(a2 - d2) if x < sig2 else Phi(a2 + d2)
        else:
            fy = Phi(-a2 - d2) if x < -sig2 else Phi(-a2 + d2)
        return fy - Phi(x / s2)

    w = lambda x: x * x if abs(x) <= 1.0 else abs(x)
    k21 = 2.0 * (quad(lambda x: w(x) * abs(D1(x)), 0.0, sig1, epsabs=1e-13)[0] +
                 quad(lambda x: w(x) * abs(D1(x)), sig1, a1_sc, epsabs=1e-13)[0])
    k22 = 2.0 * (quad(lambda x: w(x) * abs(D2(x)), lo2, sig2, epsabs=1e-13)[0] +
                 quad(lambda x: w(x) * abs(D2(x)), sig2, hi2, epsabs=1e-13)[0])
    ktilde = k21 + k22

    # Compute F_{R_2}(x) = int D1(x - y) d mu_2(y)
    # mu_2 = p2_one * (delta_{-sig2} + delta_{sig2}) - (1/s2) phi(y/s2) 1_{|y| in [lo2, hi2]} dy
    def F_R2(x):
        atom_part = p2_one * (D1(x + sig2) + D1(x - sig2))
        cont = 0.0
        for seg_lo, seg_hi in [(-hi2, -lo2), (lo2, hi2)]:
            lo = max(seg_lo, x - a1_sc)
            hi = min(seg_hi, x + a1_sc)
            if lo >= hi: continue
            brks = sorted(set([lo, hi] + [pt for pt in [x - sig1, x + sig1] if lo < pt < hi]))
            for u0, u1 in zip(brks[:-1], brks[1:]):
                cont += quad(lambda y: D1(x - y) * phi(y / s2) / s2, u0, u1, epsabs=1e-13)[0]
        return atom_part - cont

    # Check ||F_{R_2}||_inf near +-sig2 +- sig1
    eps = 1e-12 * min(sig1, d2 * s2)
    pts = []
    for base in [sig2 - sig1, sig2 + sig1]:
        pts.extend([base - eps, base + eps])
    pts.extend(np.linspace(sig2 - a1_sc - d2 * s2, sig2 + a1_sc + d2 * s2, 31))
    r2_inf = max(abs(F_R2(x)) for x in pts)

    # Integrate w(x) |F_{R_2}(x)| on positive support [max(0, lo2 - a1_sc), hi2 + a1_sc]
    # (just the R_2 contribution to kappa_1(S) and W_1(S))
    supp_lo = max(0.0, lo2 - a1_sc)
    supp_hi = hi2 + a1_sc
    brks = sorted(set([supp_lo, supp_hi] + [pt for pt in [sig2 - sig1, sig2 + sig1, 1.0] if supp_lo < pt < supp_hi]))
    k1_R2 = 0.0
    w1_R2 = 0.0
    for u0, u1 in zip(brks[:-1], brks[1:]):
        if u1 - u0 < 1e-14: continue
        k1_R2 += 2.0 * quad(lambda x: w(x) * abs(F_R2(x)), u0, u1, epsabs=1e-12, epsrel=1e-8)[0]
        w1_R2 += 2.0 * quad(lambda x: abs(F_R2(x)), u0, u1, epsabs=1e-12, epsrel=1e-8)[0]

    return {
        "k21": k21, "k22": k22, "ktilde": ktilde,
        "r2_inf": r2_inf, "k1_R2": k1_R2, "w1_R2": w1_R2,
        "r2_over_k12": r2_inf / np.sqrt(ktilde),
        "r2_over_g14": r2_inf / ((k21 * k22) ** 0.25),
        "k1R2_over_kt": k1_R2 / ktilde,
        "w1R2_over_kt34": w1_R2 / (ktilde ** 0.75),
    }

print("=" * 95)
print("ADVERSARIAL TEST A: Cross-location surgery (Y1 at 0 with r1, Y2 at a2=0.8 with d2 = c * r1^2)")
print("=" * 95)
print(f"{'r1':>7} {'d2':>9} | {'k21':>9} {'k22':>9} {'||R2||':>9} | {'R2/kt^.5':>8} {'R2/g^.25':>8} {'k1(R2)/kt':>9} {'W1(R2)/kt^.75':>13}")
for r1 in [0.1, 0.05, 0.02, 0.01]:
    for d2 in [r1 * r1, 5.0 * r1 * r1, r1]:
        res = test_cross_location(r1, a2=0.8, d2=d2, theta1=0.5)
        print(f"{r1:7.3f} {d2:9.5f} | {res['k21']:9.2e} {res['k22']:9.2e} {res['r2_inf']:9.2e} | "
              f"{res['r2_over_k12']:8.4f} {res['r2_over_g14']:8.4f} {res['k1R2_over_kt']:9.4f} {res['w1R2_over_kt34']:13.4f}")

# Check W1(S, Z) / ktilde^{3/4} on symmetric Y_r + Y_r from Test 1
print("\n" + "=" * 95)
print("ADVERSARIAL TEST B: Exact W_1(S_2, Z) / ktilde_2^{3/4} on Y_r + Y_r (theta1=theta2=0.5)")
print("=" * 95)
import sys
sys.path.append("/home/tmt/.gemini/antigravity-cli/brain/03b6506b-27cb-4e5d-8cc1-2f812e8ebea0/scratch")
# Just recompute from Test 1 formula directly
def surgery_params(r):
    p0 = 2.0 * Phi(2.0 * r) - 1.0
    m2 = p0 - 4.0 * r * phi(2.0 * r)
    return p0, np.sqrt(m2 / p0)

for r in [0.2, 0.1, 0.05, 0.02, 0.01]:
    # Quick exact eval from previous run's numbers? Better: compute exact R2 part of W1!
    p0, sr = surgery_params(r)
    s1 = np.sqrt(0.5)
    a1, sig1 = 2.0 * r * s1, sr * s1
    w = lambda x: x * x if abs(x) <= 1.0 else abs(x)
    def D1(x):
        if abs(x) >= a1: return 0.0
        fy = Phi(-2.0 * r) if x < -sig1 else (0.5 if x < sig1 else Phi(2.0 * r))
        return fy - Phi(x / s1)
    k21 = 2.0 * (quad(lambda x: w(x) * abs(D1(x)), 0.0, sig1, epsabs=1e-13)[0] +
                 quad(lambda x: w(x) * abs(D1(x)), sig1, a1, epsabs=1e-13)[0])
    kt = 2.0 * k21
    def F_R2(x):
        atom = 0.5 * p0 * (D1(x + sig1) + D1(x - sig1))
        lo, hi = max(-a1, x - a1), min(a1, x + a1)
        if lo >= hi: return atom
        brks = sorted(set([lo, hi] + [pt for pt in [x - sig1, x + sig1] if lo < pt < hi]))
        cont = sum(quad(lambda y: D1(x - y) * phi(y / s1) / s1, u0, u1, epsabs=1e-13)[0] for u0, u1 in zip(brks[:-1], brks[1:]))
        return atom - cont
    brks = sorted([0.0, 2.0 * sig1, 2.0 * a1])
    w1_R2 = 2.0 * sum(quad(lambda x: abs(F_R2(x)), u0, u1, epsabs=1e-12, epsrel=1e-9)[0] for u0, u1 in zip(brks[:-1], brks[1:]))
    print(f"r={r:6.3f} | kt={kt:10.3e} | W1(R2)={w1_R2:10.3e} | W1(R2)/kt^(3/4)={w1_R2 / (kt**0.75):8.4f}")
