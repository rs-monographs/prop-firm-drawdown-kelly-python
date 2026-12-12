<p align="center">
  <img src="assets/social-preview.svg" alt="Prop Firm Drawdown Mathematics & Optimal Position Sizing — Verified Python Companion Lab" width="100%" />
</p>

# Prop Firm Drawdown Mathematics & Optimal Position Sizing — Verified Python & Colab Laboratories

[![Verify Companion Scripts](https://github.com/rs-monographs/prop-firm-drawdown-kelly-python/actions/workflows/verify.yml/badge.svg)](https://github.com/rs-monographs/prop-firm-drawdown-kelly-python/actions/workflows/verify.yml)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Code License: MIT](https://img.shields.io/badge/code%20license-MIT-10B981.svg)](LICENSE)
[![Open Track](https://img.shields.io/badge/Open%20Track-RS%20Monographs-C2410C.svg)](https://rsmonographs.com/tracks/prop-firm-drawdown-position-sizing?utm_source=github&utm_medium=prop-firm-drawdown-kelly-python&utm_campaign=track-02&utm_content=hero-track)
[![Free 20% Sample PDF](https://img.shields.io/badge/Free%20Sample-200%20Pages%20PDF-0F172A.svg)](https://pub-a3680ffc9dfd476eb20651b1e4551ddb.r2.dev/samples/prop-firm-engineering-trailing-drawdown-mathematics_sample_20pct.pdf)

> **Absorbing-barrier ruin theory for intraday trailing drawdowns, asymmetric evaluation pass probabilities, fractional Kelly sizing, and volatility targeting.**

A profitable trading edge fails routinely under hard drawdown constraints. Intraday unrealized trailing drawdowns transform standard random walks into path-dependent absorbing-barrier problems where classical full-Kelly sizing guarantees near-certain breach. This track derives exact pass/fail probabilities, fee-adjusted expected value, fractional Kelly efficiency curves, and dynamic de-risking schedules.

- **Domain:** Quantitative Finance & Derivatives
- **Target Audience:** Proprietary traders, systematic risk officers, retail/semi-institutional funded-account traders, and quantitative portfolio allocators.
- **Prerequisites:** Discrete probability, expectation and variance, elementary Markov stopping times, and logarithmic utility.
- **Full Open Curriculum (8 Free Lectures):** [Read on RS Monographs](https://rsmonographs.com/tracks/prop-firm-drawdown-position-sizing?utm_source=github&utm_medium=prop-firm-drawdown-kelly-python&utm_campaign=track-02&utm_content=hero-track)
- **Zero-Login Interactive Browser Simulators:** [Launch Interactive Labs](https://rsmonographs.com/labs?utm_source=github&utm_medium=prop-firm-drawdown-kelly-python&utm_campaign=track-02&utm_content=hero-labs)

---

## Quick Start (Run & Verify Locally)

```bash
git clone https://github.com/rs-monographs/prop-firm-drawdown-kelly-python.git
cd prop-firm-drawdown-kelly-python
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt pytest
pytest -v
```

Run any individual verification script directly:

```bash
python scripts/trailing-drawdown-vs-eod-ruin-mathematics.py
```

---

## 8 Executable Python Laboratories & Colab Notebooks

| # | Topic & Mathematical Derivation | Python Script | Google Colab | Open Lecture & Simulator |
|---:|---|---|---|---|
| 01 | **Intraday Trailing Drawdown vs. End-of-Day Drawdown: Absorbing-Barrier Ruin Math** | [`trailing-drawdown-vs-eod-ruin-mathematics.py`](scripts/trailing-drawdown-vs-eod-ruin-mathematics.py) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rs-monographs/prop-firm-drawdown-kelly-python/blob/main/notebooks/trailing-drawdown-vs-eod-ruin-mathematics.ipynb) | [Open Lecture](https://rsmonographs.com/learn/trailing-drawdown-vs-eod-ruin-mathematics?utm_source=github&utm_medium=prop-firm-drawdown-kelly-python&utm_campaign=track-02&utm_content=table-lecture) · [Simulator](https://rsmonographs.com/labs/prop-firm-drawdown?utm_source=github&utm_medium=prop-firm-drawdown-kelly-python&utm_campaign=track-02&utm_content=table-lab) |
| 02 | **Probability of Passing a Prop Firm Evaluation via Asymmetric Gambler's Ruin** | [`prop-firm-evaluation-pass-probability-gamblers-ruin.py`](scripts/prop-firm-evaluation-pass-probability-gamblers-ruin.py) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rs-monographs/prop-firm-drawdown-kelly-python/blob/main/notebooks/prop-firm-evaluation-pass-probability-gamblers-ruin.ipynb) | [Open Lecture](https://rsmonographs.com/learn/prop-firm-evaluation-pass-probability-gamblers-ruin?utm_source=github&utm_medium=prop-firm-drawdown-kelly-python&utm_campaign=track-02&utm_content=table-lecture) · [Simulator](https://rsmonographs.com/labs/prop-firm-drawdown?utm_source=github&utm_medium=prop-firm-drawdown-kelly-python&utm_campaign=track-02&utm_content=table-lab) |
| 03 | **Optimal Bet Sizing Under a Hard Drawdown Constraint (Why Full Kelly Fails)** | [`optimal-position-sizing-drawdown-constraint.py`](scripts/optimal-position-sizing-drawdown-constraint.py) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rs-monographs/prop-firm-drawdown-kelly-python/blob/main/notebooks/optimal-position-sizing-drawdown-constraint.ipynb) | [Open Lecture](https://rsmonographs.com/learn/optimal-position-sizing-drawdown-constraint?utm_source=github&utm_medium=prop-firm-drawdown-kelly-python&utm_campaign=track-02&utm_content=table-lecture) · [Simulator](https://rsmonographs.com/labs/prop-firm-drawdown?utm_source=github&utm_medium=prop-firm-drawdown-kelly-python&utm_campaign=track-02&utm_content=table-lab) |
| 04 | **Expected Value of Multi-Account Scaling vs. Evaluation Reset Fee Bleed** | [`prop-firm-expected-value-reset-fees-math.py`](scripts/prop-firm-expected-value-reset-fees-math.py) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rs-monographs/prop-firm-drawdown-kelly-python/blob/main/notebooks/prop-firm-expected-value-reset-fees-math.ipynb) | [Open Lecture](https://rsmonographs.com/learn/prop-firm-expected-value-reset-fees-math?utm_source=github&utm_medium=prop-firm-drawdown-kelly-python&utm_campaign=track-02&utm_content=table-lecture) · [Simulator](https://rsmonographs.com/labs/prop-firm-drawdown?utm_source=github&utm_medium=prop-firm-drawdown-kelly-python&utm_campaign=track-02&utm_content=table-lab) |
| 05 | **Continuous & Discrete Kelly Criterion: Deriving f* = mu/sigma^2 and Ruin at 2f*** | [`kelly-criterion-derivation-fractional-kelly.py`](scripts/kelly-criterion-derivation-fractional-kelly.py) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rs-monographs/prop-firm-drawdown-kelly-python/blob/main/notebooks/kelly-criterion-derivation-fractional-kelly.ipynb) | [Open Lecture](https://rsmonographs.com/learn/kelly-criterion-derivation-fractional-kelly?utm_source=github&utm_medium=prop-firm-drawdown-kelly-python&utm_campaign=track-02&utm_content=table-lecture) · [Simulator](https://rsmonographs.com/labs/kelly-criterion-ruin?utm_source=github&utm_medium=prop-firm-drawdown-kelly-python&utm_campaign=track-02&utm_content=table-lab) |
| 06 | **Fractional Kelly Under Parameter Uncertainty: Half-Kelly vs. Quarter-Kelly Efficiency** | [`fractional-kelly-estimation-error-variance.py`](scripts/fractional-kelly-estimation-error-variance.py) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rs-monographs/prop-firm-drawdown-kelly-python/blob/main/notebooks/fractional-kelly-estimation-error-variance.ipynb) | [Open Lecture](https://rsmonographs.com/learn/fractional-kelly-estimation-error-variance?utm_source=github&utm_medium=prop-firm-drawdown-kelly-python&utm_campaign=track-02&utm_content=table-lecture) · [Simulator](https://rsmonographs.com/labs/kelly-criterion-ruin?utm_source=github&utm_medium=prop-firm-drawdown-kelly-python&utm_campaign=track-02&utm_content=table-lab) |
| 07 | **Risk of Ruin for Skewed & Fat-Tailed Payoffs Beyond Gaussian Formulas** | [`risk-of-ruin-asymmetric-fat-tailed-returns.py`](scripts/risk-of-ruin-asymmetric-fat-tailed-returns.py) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rs-monographs/prop-firm-drawdown-kelly-python/blob/main/notebooks/risk-of-ruin-asymmetric-fat-tailed-returns.ipynb) | [Open Lecture](https://rsmonographs.com/learn/risk-of-ruin-asymmetric-fat-tailed-returns?utm_source=github&utm_medium=prop-firm-drawdown-kelly-python&utm_campaign=track-02&utm_content=table-lecture) · [Simulator](https://rsmonographs.com/labs/kelly-criterion-ruin?utm_source=github&utm_medium=prop-firm-drawdown-kelly-python&utm_campaign=track-02&utm_content=table-lab) |
| 08 | **Dynamic Volatility Targeting & Drawdown De-Risking Rules in Python** | [`volatility-targeting-drawdown-control-python.py`](scripts/volatility-targeting-drawdown-control-python.py) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rs-monographs/prop-firm-drawdown-kelly-python/blob/main/notebooks/volatility-targeting-drawdown-control-python.ipynb) | [Open Lecture](https://rsmonographs.com/learn/volatility-targeting-drawdown-control-python?utm_source=github&utm_medium=prop-firm-drawdown-kelly-python&utm_campaign=track-02&utm_content=table-lecture) · [Simulator](https://rsmonographs.com/labs/kelly-criterion-ruin?utm_source=github&utm_medium=prop-firm-drawdown-kelly-python&utm_campaign=track-02&utm_content=table-lab) |

### Featured Interactive Browser Labs (Zero Login)

- [`/labs/prop-firm-drawdown`](https://rsmonographs.com/labs/prop-firm-drawdown?utm_source=github&utm_medium=prop-firm-drawdown-kelly-python&utm_campaign=track-02&utm_content=featured-lab)
- [`/labs/kelly-criterion-ruin`](https://rsmonographs.com/labs/kelly-criterion-ruin?utm_source=github&utm_medium=prop-firm-drawdown-kelly-python&utm_campaign=track-02&utm_content=featured-lab)

---

## Canonical Formulas, Proofs & Desk Failure Modes

### 1. Intraday Trailing Drawdown vs. End-of-Day Drawdown: Absorbing-Barrier Ruin Math

For trading P&L modeled as Brownian motion $X_t = \mu t + \sigma W_t$, reaching target $H$ before static drawdown $-D$ occurs with probability $(1 - e^{-\gamma D})/(1 - e^{-\gamma(H+D)})$, where $\gamma = 2\mu/\sigma^2$. Under continuous intraday trailing drawdown, the absorbing floor ratchets upward with every peak, collapsing pass probability to $\exp(-\gamma H / (e^{\gamma D} - 1))$—well below static and EOD rules.

$$P_{\text{trailing}}(H, D) = \exp\!\left(-\frac{\gamma H}{e^{\gamma D} - 1}\right), \qquad \gamma = \frac{2\mu}{\sigma^2}$$

- **Verified Script:** [`scripts/trailing-drawdown-vs-eod-ruin-mathematics.py`](scripts/trailing-drawdown-vs-eod-ruin-mathematics.py) · **Interactive Notebook:** [Open in Google Colab](https://colab.research.google.com/github/rs-monographs/prop-firm-drawdown-kelly-python/blob/main/notebooks/trailing-drawdown-vs-eod-ruin-mathematics.ipynb)
- **Full Derivation & Proof:** [Read Open Lecture](https://rsmonographs.com/learn/trailing-drawdown-vs-eod-ruin-mathematics?utm_source=github&utm_medium=prop-firm-drawdown-kelly-python&utm_campaign=track-02&utm_content=table-lecture) · **Browser Lab:** [Simulator](https://rsmonographs.com/labs/prop-firm-drawdown?utm_source=github&utm_medium=prop-firm-drawdown-kelly-python&utm_campaign=track-02&utm_content=table-lab)
- **Common Failure Mode:** *Intraday equity paths evolve continuously without price gaps.* → Overshoot jumps increase realized ruin probability above the continuous-time Lehoczky prediction.

### 2. Probability of Passing a Prop Firm Evaluation via Asymmetric Gambler's Ruin

Under fixed risk $R$, passing a static prop evaluation ($D$ risk units to ruin, $H$ to target) with $1:1$ payoff and win rate $p \neq 0.5$ obeys $P_{\text{pass}} = \frac{1 - (q/p)^D}{1 - (q/p)^{D+H}}$. For asymmetric $b:1$ payoffs, exact pass odds solve an absorbing Markov linear system whose characteristic root $r_0$ satisfies $p r_0^{b+1} - r_0 + q = 0$.

$$P_{\text{pass}}(D, H) = \frac{1 - \left(\frac{q}{p}\right)^D}{1 - \left(\frac{q}{p}\right)^{D+H}}, \qquad p\,r^{b+1} - r + q = 0 \;\;(\text{asymmetric } b:1)$$

- **Verified Script:** [`scripts/prop-firm-evaluation-pass-probability-gamblers-ruin.py`](scripts/prop-firm-evaluation-pass-probability-gamblers-ruin.py) · **Interactive Notebook:** [Open in Google Colab](https://colab.research.google.com/github/rs-monographs/prop-firm-drawdown-kelly-python/blob/main/notebooks/prop-firm-evaluation-pass-probability-gamblers-ruin.ipynb)
- **Full Derivation & Proof:** [Read Open Lecture](https://rsmonographs.com/learn/prop-firm-evaluation-pass-probability-gamblers-ruin?utm_source=github&utm_medium=prop-firm-drawdown-kelly-python&utm_campaign=track-02&utm_content=table-lecture) · **Browser Lab:** [Simulator](https://rsmonographs.com/labs/prop-firm-drawdown?utm_source=github&utm_medium=prop-firm-drawdown-kelly-python&utm_campaign=track-02&utm_content=table-lab)
- **Common Failure Mode:** *All trades have identical fixed risk R and identical win probability p.* → True pass probability drops sharply below the i.i.d. Markov model prediction.

### 3. Optimal Bet Sizing Under a Hard Drawdown Constraint (Why Full Kelly Fails)

Under geometric Brownian motion with full Kelly $f^* = \mu/\sigma^2$, trading at fractional Kelly $f = c f^*$ yields an exact probability $(1 - D)^{\frac{2}{c} - 1}$ of suffering a drawdown of depth $D$ from initial equity. At full Kelly ($c = 1$), this equals $1 - D$—a $90\%$ failure rate on a $10\%$ drawdown cap. Enforcing $P(\text{DD} \ge D) \le \alpha$ requires $c_{\max} = 2 / \left(1 + \frac{\ln\alpha}{\ln(1-D)}\right)$.

$$P\!\left(\inf_{t \ge 0} \frac{W_t}{W_0} \le 1 - D\right) = (1 - D)^{\frac{2}{c} - 1}, \qquad c_{\max}(D, \alpha) = \frac{2}{1 + \frac{\ln \alpha}{\ln(1 - D)}}$$

- **Verified Script:** [`scripts/optimal-position-sizing-drawdown-constraint.py`](scripts/optimal-position-sizing-drawdown-constraint.py) · **Interactive Notebook:** [Open in Google Colab](https://colab.research.google.com/github/rs-monographs/prop-firm-drawdown-kelly-python/blob/main/notebooks/optimal-position-sizing-drawdown-constraint.ipynb)
- **Full Derivation & Proof:** [Read Open Lecture](https://rsmonographs.com/learn/optimal-position-sizing-drawdown-constraint?utm_source=github&utm_medium=prop-firm-drawdown-kelly-python&utm_campaign=track-02&utm_content=table-lecture) · **Browser Lab:** [Simulator](https://rsmonographs.com/labs/prop-firm-drawdown?utm_source=github&utm_medium=prop-firm-drawdown-kelly-python&utm_campaign=track-02&utm_content=table-lab)
- **Common Failure Mode:** *Strategy Sharpe ratio eliminates drawdown risk at Full Kelly.* → Even a Sharpe 3.0 strategy faces a 90% chance of hitting a 10% drawdown if sized at Full Kelly.

### 4. Expected Value of Multi-Account Scaling vs. Evaluation Reset Fee Bleed

Running prop firm evaluations is a geometric renewal process where each attempt costs $C_{\text{eval}}$ and passes with probability $p_{\text{eval}}$, unlocking a funded account costing $C_{\text{act}}$ that achieves a net payout $V_{\text{pay}}$ with probability $p_{\text{pay}}$. Expected profit per attempt is $\mathrm{EV} = p_{\text{eval}}(p_{\text{pay}} V_{\text{pay}} - C_{\text{act}}) - C_{\text{eval}}$, requiring $p_{\text{eval}} > C_{\text{eval}} / (p_{\text{pay}} V_{\text{pay}} - C_{\text{act}})$ to avoid structural fee bleed.

$$\mathrm{EV}_{\text{attempt}} = p_{\text{eval}}\left(p_{\text{pay}}\,V_{\text{pay}} - C_{\text{act}}\right) - C_{\text{eval}}, \qquad p_{\text{eval}}^* = \frac{C_{\text{eval}}}{p_{\text{pay}}\,V_{\text{pay}} - C_{\text{act}}}$$

- **Verified Script:** [`scripts/prop-firm-expected-value-reset-fees-math.py`](scripts/prop-firm-expected-value-reset-fees-math.py) · **Interactive Notebook:** [Open in Google Colab](https://colab.research.google.com/github/rs-monographs/prop-firm-drawdown-kelly-python/blob/main/notebooks/prop-firm-expected-value-reset-fees-math.ipynb)
- **Full Derivation & Proof:** [Read Open Lecture](https://rsmonographs.com/learn/prop-firm-expected-value-reset-fees-math?utm_source=github&utm_medium=prop-firm-drawdown-kelly-python&utm_campaign=track-02&utm_content=table-lecture) · **Browser Lab:** [Simulator](https://rsmonographs.com/labs/prop-firm-drawdown?utm_source=github&utm_medium=prop-firm-drawdown-kelly-python&utm_campaign=track-02&utm_content=table-lab)
- **Common Failure Mode:** *Every passed evaluation converts reliably into a full payout.* → Setting p_pay = 1.0 dramatically overstates true evaluation EV and hides negative fee expectancy.

### 5. Continuous & Discrete Kelly Criterion: Deriving f* = mu/sigma^2 and Ruin at 2f*

The Kelly Criterion maximizes expected log wealth growth $g(f) = \mathbb{E}[\ln(1 + f R)]$. For binary bets paying $b:1$ with win rate $p$, exact optimization gives $f^* = (pb - q)/b$. Under continuous geometric Brownian motion, Itô's lemma yields $g(f) = r + f(\mu - r) - \frac{1}{2}f^2\sigma^2$, maximized at $f^* = (\mu - r)/\sigma^2$. Betting $f = 2f^*$ erases excess growth, and $f > 2f^*$ guarantees almost-sure ruin.

$$f_{\text{disc}}^* = \frac{p\,b - q}{b}, \qquad f_{\text{cont}}^* = \frac{\mu - r}{\sigma^2}, \qquad g(f) = r + f(\mu - r) - \frac{1}{2}f^2\sigma^2$$

- **Verified Script:** [`scripts/kelly-criterion-derivation-fractional-kelly.py`](scripts/kelly-criterion-derivation-fractional-kelly.py) · **Interactive Notebook:** [Open in Google Colab](https://colab.research.google.com/github/rs-monographs/prop-firm-drawdown-kelly-python/blob/main/notebooks/kelly-criterion-derivation-fractional-kelly.ipynb)
- **Full Derivation & Proof:** [Read Open Lecture](https://rsmonographs.com/learn/kelly-criterion-derivation-fractional-kelly?utm_source=github&utm_medium=prop-firm-drawdown-kelly-python&utm_campaign=track-02&utm_content=table-lecture) · **Browser Lab:** [Simulator](https://rsmonographs.com/labs/kelly-criterion-ruin?utm_source=github&utm_medium=prop-firm-drawdown-kelly-python&utm_campaign=track-02&utm_content=table-lab)
- **Common Failure Mode:** *Arithmetic return maximization E[f*R] is optimal for repeated betting.* → Traders who size by expected arithmetic return blow up even on winning systems.

### 6. Fractional Kelly Under Parameter Uncertainty: Half-Kelly vs. Quarter-Kelly Efficiency

When a strategy's expected return $\mu$ is estimated from a finite $T$-year backtest with sampling variance $\mathrm{Var}(\hat{\mu}) = \sigma^2 / T$, plugging $\hat{f} = \hat{\mu}/\sigma^2$ directly into Full Kelly suffers severe variance inflation and routinely turns realized growth negative. Maximizing expected out-of-sample log growth $\mathbb{E}[g(c\hat{f})]$ yields the exact shrinkage factor $c^* = \frac{\mathrm{SR}^2}{\mathrm{SR}^2 + 1/T} = \frac{t^2}{t^2 + 1}$, proving Half-Kelly is exact when $t = 1$.

$$c^* = \frac{\mathrm{SR}^2}{\mathrm{SR}^2 + \frac{1}{T}} = \frac{t^2}{t^2 + 1}, \qquad t = \mathrm{SR}\sqrt{T}$$

- **Verified Script:** [`scripts/fractional-kelly-estimation-error-variance.py`](scripts/fractional-kelly-estimation-error-variance.py) · **Interactive Notebook:** [Open in Google Colab](https://colab.research.google.com/github/rs-monographs/prop-firm-drawdown-kelly-python/blob/main/notebooks/fractional-kelly-estimation-error-variance.ipynb)
- **Full Derivation & Proof:** [Read Open Lecture](https://rsmonographs.com/learn/fractional-kelly-estimation-error-variance?utm_source=github&utm_medium=prop-firm-drawdown-kelly-python&utm_campaign=track-02&utm_content=table-lecture) · **Browser Lab:** [Simulator](https://rsmonographs.com/labs/kelly-criterion-ruin?utm_source=github&utm_medium=prop-firm-drawdown-kelly-python&utm_campaign=track-02&utm_content=table-lab)
- **Common Failure Mode:** *Backtested Sharpe ratio is an unbiased draw from a single hypothesis test.* → Even c* = t^2 / (t^2 + 1) over-allocates leverage when fed an overfitted t-statistic.

### 7. Risk of Ruin for Skewed & Fat-Tailed Payoffs Beyond Gaussian Formulas

Classical Gaussian risk-of-ruin formulas $\psi_{\text{Gauss}}(B) = \exp(-2\mu B / \sigma^2)$ depend only on mean and variance, ignoring skewness and left-tail crash jumps. For any i.i.d. trade payoff $X$ with positive mean $\mu > 0$ and finite exponential moments, exact ruin probability obeys Lundberg's inequality $\psi(B) \le e^{-R^* B}$, where the adjustment coefficient $R^* > 0$ is the unique positive root of $\mathbb{E}[e^{-R^* X}] = 1$—capturing all higher-order tail cumulants.

$$\psi(B) \le e^{-R^* B}, \qquad \text{where } R^* > 0 \text{ solves } M_X(-R^*) = \mathbb{E}\!\left[e^{-R^* X}\right] = 1$$

- **Verified Script:** [`scripts/risk-of-ruin-asymmetric-fat-tailed-returns.py`](scripts/risk-of-ruin-asymmetric-fat-tailed-returns.py) · **Interactive Notebook:** [Open in Google Colab](https://colab.research.google.com/github/rs-monographs/prop-firm-drawdown-kelly-python/blob/main/notebooks/risk-of-ruin-asymmetric-fat-tailed-returns.ipynb)
- **Full Derivation & Proof:** [Read Open Lecture](https://rsmonographs.com/learn/risk-of-ruin-asymmetric-fat-tailed-returns?utm_source=github&utm_medium=prop-firm-drawdown-kelly-python&utm_campaign=track-02&utm_content=table-lecture) · **Browser Lab:** [Simulator](https://rsmonographs.com/labs/kelly-criterion-ruin?utm_source=github&utm_medium=prop-firm-drawdown-kelly-python&utm_campaign=track-02&utm_content=table-lab)
- **Common Failure Mode:** *Gaussian mean-variance formula exp(-2*mu*B/sigma^2) captures tail ruin accurately.* → Short-volatility and carry desks severely underestimate bankruptcy probability and over-lever their books.

### 8. Dynamic Volatility Targeting & Drawdown De-Risking Rules in Python

Dynamic volatility targeting sets portfolio leverage to $w_{\text{vol},t} = \min(w_{\max}, \sigma_{\text{target}} / \hat{\sigma}_t)$ using an EWMA volatility forecast $\hat{\sigma}_t$, stabilizing realized variance across market regimes. Multiplying by a CPPI drawdown-cushion de-risking factor $m(D_t) = \max(0, 1 - D_t / D_{\max})$ yields effective weight $w_{\text{eff},t} = w_{\text{vol},t}\,m(D_t)$, mathematically guaranteeing $D_t < D_{\max}$ in continuous time while bounding discrete overnight gap breaches.

$$w_{\text{eff},t} = \min\!\left(w_{\max},\, \frac{\sigma_{\text{target}}}{\hat{\sigma}_t}\right) \cdot \max\!\left(0,\, 1 - \frac{D_t}{D_{\max}}\right)$$

- **Verified Script:** [`scripts/volatility-targeting-drawdown-control-python.py`](scripts/volatility-targeting-drawdown-control-python.py) · **Interactive Notebook:** [Open in Google Colab](https://colab.research.google.com/github/rs-monographs/prop-firm-drawdown-kelly-python/blob/main/notebooks/volatility-targeting-drawdown-control-python.ipynb)
- **Full Derivation & Proof:** [Read Open Lecture](https://rsmonographs.com/learn/volatility-targeting-drawdown-control-python?utm_source=github&utm_medium=prop-firm-drawdown-kelly-python&utm_campaign=track-02&utm_content=table-lecture) · **Browser Lab:** [Simulator](https://rsmonographs.com/labs/kelly-criterion-ruin?utm_source=github&utm_medium=prop-firm-drawdown-kelly-python&utm_campaign=track-02&utm_content=table-lab)
- **Common Failure Mode:** *Using current-day return r_t inside sigma_hat_t is acceptable in backtests.* → Look-ahead bias makes simulated crash drawdowns look artificially tiny and fails live.


---

## Companion Treatise (Full Reference Monograph)

<table>
  <tr>
    <td width="190" valign="top">
      <a href="https://rsmonographs.com/monographs/prop-firm-engineering-trailing-drawdown-mathematics?utm_source=github&utm_medium=prop-firm-drawdown-kelly-python&utm_campaign=track-02&utm_content=monograph-page">
        <img src="https://rsmonographs.com/media/flow/covers/prop-firm-engineering-trailing-drawdown-mathematics.webp" alt="Prop Firm Engineering: Mathematical Survival & Scaling Cover" width="175" />
      </a>
    </td>
    <td valign="top">
      <h3><a href="https://rsmonographs.com/monographs/prop-firm-engineering-trailing-drawdown-mathematics?utm_source=github&utm_medium=prop-firm-drawdown-kelly-python&utm_campaign=track-02&utm_content=monograph-page">Prop Firm Engineering: Mathematical Survival & Scaling</a></h3>
      <p><em>Barrier-Option Structure of Funded Evaluations, Trailing Drawdown Absorbing States, Optimal Sizing, Monte Carlo Pass Rates & Multi-Account Allocation</em></p>
      <ul>
        <li><strong>Scope:</strong> 951 typeset pages · 266+ step-by-step worked problems · 89+ native vector SVG diagrams</li>
        <li><strong>Formats:</strong> Dual Swiss Paper Light &amp; Carbon Obsidian OLED Dark PDFs (KaTeX + verified SciPy/SymPy math)</li>
        <li><strong>Free Proof of Rigor:</strong> <a href="https://pub-a3680ffc9dfd476eb20651b1e4551ddb.r2.dev/samples/prop-firm-engineering-trailing-drawdown-mathematics_sample_20pct.pdf">Download Free 20% Sample PDF (200 pages)</a> — no login required</li>
        <li><strong>Discount &amp; L&amp;D Reimbursement:</strong> 15% off with `LAUNCH15` (20% off for students/faculty with `ACADEMIC20`). Automatic VAT/tax receipts issued at checkout for corporate L&amp;D / study-budget reimbursement.</li>
      </ul>
      <p><strong>Links:</strong> [Inspect Look Inside & Ch. 1](https://rsmonographs.com/monographs/prop-firm-engineering-trailing-drawdown-mathematics?utm_source=github&utm_medium=prop-firm-drawdown-kelly-python&utm_campaign=track-02&utm_content=monograph-page) · [Download Free 20% Sample PDF (200 pp.)](https://pub-a3680ffc9dfd476eb20651b1e4551ddb.r2.dev/samples/prop-firm-engineering-trailing-drawdown-mathematics_sample_20pct.pdf) · [Digital Edition ($54) on Gumroad](https://gum.co/iuczwd?utm_source=github&utm_medium=prop-firm-drawdown-kelly-python&utm_campaign=track-02&utm_content=checkout-gumroad)</p>
    </td>
  </tr>
</table>

### Related Monographs in This Curriculum

- **[The Mathematics of Risk Management & Position Sizing](https://rsmonographs.com/monographs/mathematics-of-risk-management-and-position-sizing?utm_source=github&utm_medium=prop-firm-drawdown-kelly-python&utm_campaign=track-02&utm_content=secondary-monograph)** — 975 pp. · 261+ worked problems · [Free 20% Sample PDF](https://pub-a3680ffc9dfd476eb20651b1e4551ddb.r2.dev/samples/mathematics-of-risk-management-and-position-sizing_sample_20pct.pdf)
- **[Systematic Trading & Quantitative Backtest Validation](https://rsmonographs.com/monographs/systematic-trading-backtest-validation-anti-overfitting?utm_source=github&utm_medium=prop-firm-drawdown-kelly-python&utm_campaign=track-02&utm_content=secondary-monograph)** — 1029 pp. · 254+ worked problems · [Free 20% Sample PDF](https://pub-a3680ffc9dfd476eb20651b1e4551ddb.r2.dev/samples/systematic-trading-backtest-validation-anti-overfitting_sample_20pct.pdf)

---

## Explore the Rest of the RS Monographs GitHub Network

- **Central Index, All 58 Volumes & Official Errata:** [`rs-monographs/quantitative-monographs-labs`](https://github.com/rs-monographs/quantitative-monographs-labs)
- [`rs-monographs/systematic-trading-backtest-validation-python`](https://github.com/rs-monographs/systematic-trading-backtest-validation-python) — Systematic Trading Validation, Order Flow & Crypto Perpetuals
- [`rs-monographs/0dte-options-gex-python`](https://github.com/rs-monographs/0dte-options-gex-python) — 0DTE Options, Dealer Gamma Exposure (GEX) & Pin Risk
- [`rs-monographs/quant-interview-probability-martingales-python`](https://github.com/rs-monographs/quant-interview-probability-martingales-python) — Quant Interview Mathematics: Probability, Markov Chains & Martingales

---

## Errata, Bug Reports & Academic Citation

- **Found a typo, edge case, or numerical discrepancy?** Report it in the [Official RS Monographs Errata Tracker](https://github.com/rs-monographs/quantitative-monographs-labs/issues/new?template=errata.yml).
- **Citation:** Click **"Cite this repository"** in the GitHub sidebar (powered by [`CITATION.cff`](CITATION.cff)) or use BibTeX:

```bibtex
@software{rsmonographs_prop_firm_drawdown_kelly_python,
  author = {RS Monographs Editorial Desk},
  title  = {Prop Firm Drawdown Mathematics & Optimal Position Sizing — Verified Python Companion Laboratories},
  year   = {2026},
  url    = {https://github.com/rs-monographs/prop-firm-drawdown-kelly-python},
  note   = {Companion code for Prop Firm Engineering: Mathematical Survival & Scaling (https://rsmonographs.com/tracks/prop-firm-drawdown-position-sizing)}
}
```

## License

All Python scripts and Jupyter notebooks in this repository are released under the **MIT License** (see [`LICENSE`](LICENSE)). Linked full-text monographs, sample PDFs, and editorial diagrams remain **Copyright © 2026 RS Monographs — All Rights Reserved**.
