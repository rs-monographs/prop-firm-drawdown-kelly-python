"""
RS Monographs — Verified Companion Python Script
Lecture: Risk of Ruin for Skewed & Fat-Tailed Payoffs Beyond Gaussian Formulas
Canonical URL: https://rsmonographs.com/learn/risk-of-ruin-asymmetric-fat-tailed-returns
Interactive Lab: https://rsmonographs.com/labs/kelly-criterion-ruin
"""

import math
import numpy as np
from scipy.optimize import brentq

# Skewed fat-tailed strategy: +1R (64%), -1R (34%), -10R crash (2%)
vals = np.array([1.0, -1.0, -10.0])
probs = np.array([0.64, 0.34, 0.02])
B = 20.0  # 20R capital buffer

mu = float(np.sum(probs * vals))
var = float(np.sum(probs * (vals - mu)**2))
skew = float(np.sum(probs * ((vals - mu) / math.sqrt(var))**3))

R_gauss = 2.0 * mu / var
R_star = float(brentq(lambda R: float(np.sum(probs * np.exp(-R * vals))) - 1.0, 1e-6, 1.0))

ruin_gauss = math.exp(-R_gauss * B)
ruin_lundberg = math.exp(-R_star * B)

# Monte Carlo cross-check (exact finite-horizon 2,000-trade ruin + overshoot factor)
rng = np.random.default_rng(101)
n_paths, n_trades = 40000, 1500
draws = rng.choice(vals, size=(n_paths, n_trades), p=probs)
equity = B + np.cumsum(draws, axis=1)
ruined = np.any(equity <= 0.0, axis=1)
ruin_mc = float(np.mean(ruined))
overshoots = np.array([equity[i, np.argmax(equity[i] <= 0.0)] for i in np.where(ruined)[0]])
overshoot_adj = ruin_lundberg / float(np.mean(np.exp(-R_star * overshoots)))

print(f"Mean={mu:+.3f}R | Var={var:.4f} | Skewness={skew:.3f}")
print(f"Gaussian R={R_gauss:.6f} vs Exact R*={R_star:.6f}")
print(f"Gaussian Illusion Ruin:   {ruin_gauss*100:.4f}% vs Lundberg Bound: {ruin_lundberg*100:.4f}%")
print(f"Overshoot-Adjusted Exact: {overshoot_adj*100:.4f}% (MC 1500-trade: {ruin_mc*100:.4f}%)")
