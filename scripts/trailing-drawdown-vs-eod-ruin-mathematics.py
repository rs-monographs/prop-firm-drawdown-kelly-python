"""
RS Monographs — Verified Companion Python Script
Lecture: Intraday Trailing Drawdown vs. End-of-Day Drawdown: Absorbing-Barrier Ruin Math
Canonical URL: https://rsmonographs.com/learn/trailing-drawdown-vs-eod-ruin-mathematics
Interactive Lab: https://rsmonographs.com/labs/prop-firm-drawdown
"""

import math
import numpy as np

def pass_probs_exact(mu, sigma, H, D):
    if abs(mu) < 1e-12:
        return D / (H + D), math.exp(-H / D)
    gam = 2.0 * mu / (sigma**2)
    return (1.0 - math.exp(-gam * D)) / (1.0 - math.exp(-gam * (H + D))), math.exp(-gam * H / (math.exp(gam * D) - 1.0))

mu, sigma, H, D = 100.0, 500.0, 3000.0, 2500.0
p_static, p_trailing = pass_probs_exact(mu, sigma, H, D)
_, p_eod_approx = pass_probs_exact(mu, sigma, H, D + 0.582597 * sigma)

# Monte Carlo cross-check of daily EOD (dt=1.0) vs fine intraday (dt=0.02) trailing DD
rng = np.random.default_rng(42)
def sim_trailing(dt, n_paths=6000):
    passed = 0
    for _ in range(n_paths):
        x, hwm = 0.0, 0.0
        while True:
            xs = x + np.cumsum(rng.normal(mu * dt, sigma * math.sqrt(dt), size=300))
            hwms = np.maximum(hwm, np.maximum.accumulate(xs))
            ih = np.argmax(xs >= H) if np.any(xs >= H) else 10**9
            id_ = np.argmax(hwms - xs >= D) if np.any(hwms - xs >= D) else 10**9
            if ih < 10**9 or id_ < 10**9:
                passed += int(ih < id_); break
            x, hwm = float(xs[-1]), float(hwms[-1])
    return passed / n_paths

print(f"Exact Static DD Pass Prob:         {p_static*100:.4f}%")
print(f"Exact Continuous Trailing Prob:    {p_trailing*100:.4f}% (intraday MC: {sim_trailing(0.02)*100:.2f}%)")
print(f"Daily EOD Trailing (BGK Approx):   {p_eod_approx*100:.4f}% (EOD MC:      {sim_trailing(1.0)*100:.2f}%)")
print(f"Intraday vs Static Survival Tax:   {(p_trailing - p_static)*100:+.2f} percentage points")
