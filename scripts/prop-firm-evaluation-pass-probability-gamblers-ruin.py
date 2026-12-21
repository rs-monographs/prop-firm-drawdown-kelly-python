"""
RS Monographs — Verified Companion Python Script
Lecture: Probability of Passing a Prop Firm Evaluation via Asymmetric Gambler's Ruin
Canonical URL: https://rsmonographs.com/learn/prop-firm-evaluation-pass-probability-gamblers-ruin
Interactive Lab: https://rsmonographs.com/labs/prop-firm-drawdown
"""

import numpy as np
from scipy.optimize import brentq

def gamblers_ruin_symmetric(p, D, H):
    r = (1.0 - p) / p
    return D / (D + H) if abs(p - 0.5) < 1e-12 else (1.0 - r**D) / (1.0 - r**(D + H))

def absorbing_markov_pass(p, b_int, D, H):
    n = D + H - 1
    Q, R_pass = np.zeros((n, n)), np.zeros(n)
    for s in range(1, n + 1):
        idx = s - 1
        if s > 1: Q[idx, idx - 1] += 1.0 - p
        if s + b_int >= D + H: R_pass[idx] += p
        else: Q[idx, idx + b_int] += p
    M = np.eye(n) - Q
    return float(np.linalg.solve(M, R_pass)[D - 1]), float(np.linalg.solve(M, np.ones(n))[D - 1])

p, D, H = 0.54, 10, 12
p_closed = gamblers_ruin_symmetric(p, D, H)
p_markov, exp_trades = absorbing_markov_pass(p, 1, D, H)
p_asym, trades_asym = absorbing_markov_pass(0.36, 2, D, H)
r0 = brentq(lambda r: 0.36 * r**3 - r + 0.64, 1e-6, 0.999999)
wald_approx = (1.0 - r0**D) / (1.0 - r0**(D + H))

print(f"1:1 Closed-Form Pass Prob (p=0.54):   {p_closed*100:.4f}%")
print(f"1:1 Exact Markov Cross-Check:         {p_markov*100:.4f}% (diff: {abs(p_closed - p_markov):.2e}, E[trades]={exp_trades:.1f})")
print(f"2:1 Exact Markov Pass Prob (p=0.36):  {p_asym*100:.4f}% (E[trades]={trades_asym:.1f})")
print(f"2:1 Wald Root r0={r0:.5f} Approx:    {wald_approx*100:.4f}% (overshoot gap: {(wald_approx-p_asym)*100:+.2f} pp)")
