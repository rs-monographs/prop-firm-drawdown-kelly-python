"""
RS Monographs — Verified Companion Python Script
Lecture: Dynamic Volatility Targeting & Drawdown De-Risking Rules in Python
Canonical URL: https://rsmonographs.com/learn/volatility-targeting-drawdown-control-python
Interactive Lab: https://rsmonographs.com/labs/kelly-criterion-ruin
"""

import math
import numpy as np

def compute_dynamic_weight(sigma_target, sigma_hat, w_max, D_cur, D_max):
    w_vol = min(w_max, sigma_target / sigma_hat)
    m_dd = max(0.0, 1.0 - D_cur / D_max)
    return w_vol, m_dd, w_vol * m_dd

sigma_target, sigma_hat, w_max, D_cur, D_max = 0.12, 0.24, 1.50, 0.06, 0.10
w_vol, m_dd, w_eff = compute_dynamic_weight(sigma_target, sigma_hat, w_max, D_cur, D_max)

# Lagged backtest simulation: 2,000 trading days with a 250-day 36% volatility crisis
rng = np.random.default_rng(314)
regimes = np.where((np.arange(2000) >= 600) & (np.arange(2000) < 850), 0.36, 0.14)
daily_ret = rng.normal(0.08 / 252.0, regimes / math.sqrt(252.0))

var_ewma, w_st, w_dyn, hwm_st, hwm_dyn, dd_st, dd_dyn = (0.14**2) / 252.0, 1.0, 1.0, 1.0, 1.0, 0.0, 0.0
for r in daily_ret:
    _, _, wt = compute_dynamic_weight(sigma_target, math.sqrt(var_ewma * 252.0), w_max, 1.0 - w_dyn / hwm_dyn, D_max)
    w_st, w_dyn = w_st * (1.0 + r), w_dyn * (1.0 + wt * r)
    hwm_st, hwm_dyn = max(hwm_st, w_st), max(hwm_dyn, w_dyn)
    dd_st, dd_dyn = max(dd_st, 1.0 - w_st / hwm_st), max(dd_dyn, 1.0 - w_dyn / hwm_dyn)
    var_ewma = 0.94 * var_ewma + 0.06 * (r**2)

print(f"Vol-Target Weight w_vol:    {w_vol:.4f} | CPPI Multiplier m(D): {m_dd:.4f}")
print(f"Effective Position Weight:  {w_eff:.4f} (gap crash tolerance: {-D_max/w_vol*100:.1f}%)")
print(f"Static 1x Max Drawdown:     {dd_st*100:.2f}% (Terminal Wealth: {w_st:.3f}x)")
print(f"Vol+CPPI Max Drawdown:      {dd_dyn*100:.2f}% <= {D_max*100:.0f}% Floor (Wealth: {w_dyn:.3f}x)")
