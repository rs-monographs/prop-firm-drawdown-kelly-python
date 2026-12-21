"""
RS Monographs — Verified Companion Python Script
Lecture: Fractional Kelly Under Parameter Uncertainty: Half-Kelly vs. Quarter-Kelly Efficiency
Canonical URL: https://rsmonographs.com/learn/fractional-kelly-estimation-error-variance
Interactive Lab: https://rsmonographs.com/labs/kelly-criterion-ruin
"""

import math
import numpy as np

def optimal_kelly_shrinkage(sr, T_years):
    t_sq = (sr**2) * T_years
    return t_sq / (t_sq + 1.0)

def expected_oos_growth(c, sr, T_years):
    return c * (sr**2) - 0.5 * (c**2) * (sr**2 + 1.0 / T_years)

sr, T_years, sigma = 0.80, 2.0, 0.20
mu = sr * sigma
c_opt = optimal_kelly_shrinkage(sr, T_years)
g_opt_exact = expected_oos_growth(c_opt, sr, T_years)
g_full_exact = expected_oos_growth(1.0, sr, T_years)
g_half_exact = expected_oos_growth(0.5, sr, T_years)

# Monte Carlo cross-check over 500,000 noisy T-year backtest estimates
rng = np.random.default_rng(77)
mu_hat = rng.normal(mu, sigma / math.sqrt(T_years), size=500000)
f_hat = mu_hat / (sigma**2)

def mc_oos_growth(c):
    f = c * f_hat
    return float(np.mean(f * mu - 0.5 * (f * sigma)**2))

print(f"Signal t^2 = SR^2 * T:            {(sr**2)*T_years:.4f} (t = {sr*math.sqrt(T_years):.4f})")
print(f"Optimal Shrinkage c*:             {c_opt*100:.4f}% of sample Kelly")
print(f"OOS Growth at c* (exact vs MC):   {g_opt_exact*100:.4f}% vs {mc_oos_growth(c_opt)*100:.4f}%")
print(f"OOS Growth Full vs Half Kelly:    {g_full_exact*100:.4f}% vs {g_half_exact*100:.4f}% (MC: {mc_oos_growth(1.0)*100:.4f}% vs {mc_oos_growth(0.5)*100:.4f}%)")
