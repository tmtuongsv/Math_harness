# Probability Proof Rigor Checklist

Verify every item below before marking a lemma or theorem complete:

1. **Ambient space & filtration:** Are $(\Omega, \mathcal{F}, \mathbb{P})$ and $(\mathcal{F}_t)$ (if dynamic/martingale) stated unambiguously?
2. **Measurability:** Is every composition, supremum/infimum over uncountable vs. countable index sets, and product-space function explicitly measurable?
3. **Integrability & $\sigma$-finiteness:** Are $\mathbb{E}|X| < \infty$, $L^p$ norms, or $\sigma$-finiteness conditions checked before applying $\mathbb{E}$, $\mathrm{Var}$, conditional expectation, or Fubini–Tonelli?
4. **Interchange of limits & expectations:** Which theorem justifies swapping $\lim$, $\sum$, $\int$, or $\partial/\partial \theta$ (MCT, Fatou's lemma, DCT with explicit dominating integrable function, uniform integrability)?
5. **Mode of convergence:** Are $\xrightarrow{a.s.}$, $\xrightarrow{p}$, $\xrightarrow{d}$, and $L^p$ distinguished accurately, and are continuous mapping / Slutsky / Skorokhod hypotheses satisfied?
6. **Constants & edge cases:** Do bounds hold at $n = 1$, $t = 0$, zero variance $\sigma = 0$, and boundary exponents?
