"""
RS Monographs — Verified Companion Python Script
Lecture: Continuous & Discrete Kelly Criterion: Deriving f* = mu/sigma^2 and Ruin at 2f*
Canonical URL: https://rsmonographs.com/learn/kelly-criterion-derivation-fractional-kelly
Interactive Lab: https://rsmonographs.com/labs/kelly-criterion-ruin
"""

import math
import numpy as np
from scipy.optimize import minimize_scalar, brentq

def discrete_log_growth(f, p, b):
    if f <= 0.0 or f >= 1.0:
        return -1e9
    return p * math.log(1.0 + f * b) + (1.0 - p) * math.log(1.0 - f)

p, b = 0.55, 1.5
f_exact = (p * b - (1.0 - p)) / b

# Numerical optimization cross-check
res = minimize_scalar(lambda f: -discrete_log_growth(f, p, b), bounds=(1e-6, 0.999999), method='bounded')
f_num = float(res.x)
g_full = discrete_log_growth(f_exact, p, b)
g_half = discrete_log_growth(0.5 * f_exact, p, b)
f_zero = brentq(lambda f: discrete_log_growth(f, p, b), f_exact, 0.999999)

# Continuous GBM equivalence check (r=0, mu=0.12, sigma=0.20)
mu, sigma = 0.12, 0.20
f_cont = mu / (sigma**2)
g_cont_opt = f_cont * mu - 0.5 * (f_cont * sigma)**2
g_cont_2f = (2.0 * f_cont) * mu - 0.5 * (2.0 * f_cont * sigma)**2

print(f"Discrete Kelly f* (exact vs opt):  {f_exact*100:.4f}% vs {f_num*100:.4f}%")
print(f"Discrete Growth Full vs Half:      {g_full*100:.4f}% vs {g_half*100:.4f}% (share: {g_half/g_full*100:.2f}%)")
print(f"Discrete Zero-Growth Cliff f_zero: {f_zero*100:.4f}% ({f_zero/f_exact:.3f}x f*)")
print(f"Continuous Kelly f*={f_cont:.2f} | g(f*)={g_cont_opt*100:.2f}% | g(2f*)={g_cont_2f*100:.6f}%")
