#!/usr/bin/env python3
"""Numerical checks for Lemma 4.1, Theorem 3.1 constants, the analytic Cantelli bound
(patch m3), and the uniform constants of Theorem 3.2 (patch m1).
Exit code 0 = all checks PASS."""
# claim-hash: lem:triangle_weight=a73497a6d569
# claim-hash: thm:w1_upper=496d806187ba
import sys
import numpy as np
from scipy.stats import norm
from scipy.integrate import quad

L = norm.pdf(0.0)
ok = True


def check(name, cond, info=""):
    global ok
    ok &= bool(cond)
    print(f"[{'PASS' if cond else 'FAIL'}] {name} {info}")


# 1. Lemma 4.1: I(x0,a) >= a^4/36 for a in (0,3/2)
worst = np.inf
for a in np.linspace(0.02, 1.4999, 120):
    t = np.linspace(0, a, 2001)
    for x0 in np.linspace(-3, 3, 961):
        x = x0 + t
        w = np.where(np.abs(x) <= 1, x**2, np.abs(x))
        worst = min(worst, np.trapezoid((a - t) * w, t) / a**4)
check("Lemma 4.1 min I/a^4 >= 1/36 (grid, tol 1e-6)", worst >= 1/36 - 1e-6, f"min={worst:.7f}")

# 2. Constants of Theorem 3.1
A = 12**(1/3) * (36 * L**3)**(1/6)
CW = 1 + 2/(3*np.sqrt(3)) * A**1.5
lam = np.linspace(0, 1, 200001)
check("A ~ 2.6276", abs(A - 2.6276) < 1e-3, f"A={A:.5f}")
check("C_W1 = max_lambda A(1-l)^(1/3)+l", abs(CW - np.max(A*(1-lam)**(1/3) + lam)) < 1e-6, f"C_W1={CW:.6f}")
check("C_W1 <= sqrt(8)", CW <= np.sqrt(8))

# 3. Patch m3: analytic Cantelli bound
xs = np.linspace(0, 6, 600001)
sup_exact = np.max(np.maximum(1/(1+xs**2) - norm.cdf(-xs), norm.cdf(-xs)))
bound = 0.5 + 1/(4*np.pi)
check("sup <= 1/2 + 1/(4 pi)", sup_exact <= bound, f"sup={sup_exact:.6f}, bound={bound:.6f}")
check("a = bound/L < 3/2", bound / L < 1.5, f"a<={bound/L:.4f}")

# 4. Cantelli self-contained proof: P(X>=x) <= (1+u^2)/(x+u)^2 at u=1/x equals 1/(1+x^2)
x = np.linspace(0.05, 10, 2000)
check("Cantelli algebra", np.allclose((1 + (1/x)**2) / (x + 1/x)**2, 1/(1 + x**2)))

# 5. Patch m1: uniform constants on r in (0, 1/5]
phis = norm.pdf(0.4)
Ck = 64/3 * L
bad = 0
for r in np.linspace(0.002, 0.2, 100):
    p0 = 2*norm.cdf(2*r) - 1
    s2 = quad(lambda t: t*t*norm.pdf(t), -2*r, 2*r)[0] / p0
    k_up = 16/3 * p0 * r**3
    bad += not (k_up <= Ck * r**4 + 1e-15)
    bad += not (p0/4 >= phis * r - 1e-15)
    bad += not (s2 >= 4/3 * phis/L * r**2 - 1e-15)
    bad += not (s2/4 * phis >= phis**2/(3*L) * r**2 - 1e-15)
check("Theorem 3.2 uniform bounds on (0,1/5]", bad == 0, f"violations={bad}")
c1, c3 = phis/5, phis**2/(75*L)
check("c1,c3 >0", c1 > 0 and c3 > 0, f"c1={c1:.4f}, c3={c3:.5f}")

# 6. Theorem 3.1 on random discrete laws
rng = np.random.default_rng(1)
xg = np.linspace(-12, 12, 240001); dx = xg[1] - xg[0]; Ph = norm.cdf(xg)
rD = rW = 0
for _ in range(200):
    n = rng.integers(2, 6)
    pts = rng.normal(size=n) * rng.uniform(.3, 2, size=n); pr = rng.dirichlet(np.ones(n))
    pts -= (pr*pts).sum(); pts /= np.sqrt((pr*pts**2).sum())
    o = np.argsort(pts); cp = np.concatenate([[0], np.cumsum(pr[o])])
    F = cp[np.searchsorted(pts[o], xg, side='right')]
    g = np.abs(F - Ph); D = g.max(); W = g.sum()*dx
    k = (np.where(np.abs(xg) <= 1, xg**2, np.abs(xg)) * g).sum()*dx
    rD = max(rD, D / ((36*L**3)**.25 * k**.25)); rW = max(rW, W / (CW * k**.5))
check("Theorem 3.1 random laws", rD <= 1 and rW <= 1, f"max ratios {rD:.3f}, {rW:.3f}")

assert ok, "One or more numerical checks failed"
print("ALL PASS")
sys.exit(0)
