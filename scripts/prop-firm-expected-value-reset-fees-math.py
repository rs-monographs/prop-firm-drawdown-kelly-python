"""
RS Monographs — Verified Companion Python Script
Lecture: Expected Value of Multi-Account Scaling vs. Evaluation Reset Fee Bleed
Canonical URL: https://rsmonographs.com/learn/prop-firm-expected-value-reset-fees-math
Interactive Lab: https://rsmonographs.com/labs/prop-firm-drawdown
"""

import math
import numpy as np

def prop_ev_metrics(c_eval, c_act, p_eval, p_pay, v_pay):
    ev_attempt = p_eval * (p_pay * v_pay - c_act) - c_eval
    cost_per_funded = c_eval / p_eval + c_act
    ev_per_funded = p_pay * v_pay - cost_per_funded
    p_be = c_eval / (p_pay * v_pay - c_act)
    p_joint = p_eval * p_pay
    bullets_99 = math.ceil(math.log(0.01) / math.log(1.0 - p_joint))
    return ev_attempt, ev_per_funded, p_be, bullets_99

c_eval, c_act, p_eval, p_pay, v_pay = 150.0, 150.0, 0.30, 0.60, 2000.0
ev_att, ev_fnd, p_be, bullets_99 = prop_ev_metrics(c_eval, c_act, p_eval, p_pay, v_pay)

# Monte Carlo cross-check of 200,000 evaluation cycles
rng = np.random.default_rng(2026)
n_sim = 200000
passed = rng.random(n_sim) < p_eval
paid = passed & (rng.random(n_sim) < p_pay)
pnl = -c_eval - c_act * passed + v_pay * paid
ev_mc = float(np.mean(pnl))
std_mc = float(np.std(pnl))

print(f"Exact EV per Evaluation Attempt:   ${ev_att:.2f} (MC: ${ev_mc:.2f}, std: ${std_mc:.2f})")
print(f"Exact EV per Funded Cycle:         ${ev_fnd:.2f}")
print(f"Breakeven Evaluation Pass Rate:    {p_be*100:.4f}%")
print(f"Evaluation Bullets for 99% Surv:   {bullets_99} attempts (${bullets_99 * c_eval:.0f} fee budget)")
