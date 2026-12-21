"""
RS Monographs — Verified Companion Python Script
Lecture: Optimal Bet Sizing Under a Hard Drawdown Constraint (Why Full Kelly Fails)
Canonical URL: https://rsmonographs.com/learn/optimal-position-sizing-drawdown-constraint
Interactive Lab: https://rsmonographs.com/labs/prop-firm-drawdown
"""

import math
import numpy as np

def drawdown_breach_prob(D, c):
    return 1.0 if c >= 2.0 else (1.0 - D) ** (2.0 / c - 1.0)

def max_kelly_fraction(D, alpha):
    return 2.0 / (1.0 + math.log(alpha) / math.log(1.0 - D))

D, alpha = 0.10, 0.05
c_max = max_kelly_fraction(D, alpha)
p_full, p_half, p_check = drawdown_breach_prob(D, 1.0), drawdown_breach_prob(D, 0.5), drawdown_breach_prob(D, c_max)
growth_share = 2.0 * c_max - c_max**2

# Monte Carlo GBM verification at c = c_max (mu=0.30, sigma=0.20 => f*=7.5)
rng = np.random.default_rng(99)
mu, sigma = 0.30, 0.20
f = c_max * (mu / sigma**2)
mu_l, sig_l, dt = f * mu - 0.5 * (f * sigma)**2, f * sigma, 1.0 / 252.0
z = rng.normal(0.0, 1.0, size=(20000, 1500))
log_w = np.cumsum(mu_l * dt + sig_l * math.sqrt(dt) * z, axis=1)
p_mc = float(np.mean(np.any(log_w <= math.log(1.0 - D), axis=1)))

print(f"Full-Kelly (c=1.0) Breach Prob (10% DD):  {p_full*100:.2f}%")
print(f"Half-Kelly (c=0.5) Breach Prob (10% DD):  {p_half*100:.2f}%")
print(f"Max Kelly Fraction for alpha=5%:          {c_max*100:.4f}% of full Kelly (verify P={p_check*100:.2f}%)")
print(f"MC Verification (1500 trading days):      {p_mc*100:.2f}% | Log-growth share: {growth_share*100:.2f}%")
