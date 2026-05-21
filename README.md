# ETF Strategy Backtesting & Analytics Platform

A beginner-friendly Python project to **download ETF data**, **compute indicators**, **backtest simple rules-based strategies**, and **analyze performance and risk**.

Built for showcasing practical quant skills when applying to junior quant trader roles.

## Features

- Load historical ETF price data (`yfinance`)
- Compute technical indicators (SMA, EMA, RSI, volatility)
- Backtest beginner strategies:
  - Buy & Hold
  - SMA Crossover
  - RSI Mean Reversion
- Compare portfolios/strategies
- Performance metrics:
  - CAGR
  - Sharpe ratio
  - Max drawdown
  - Volatility
  - Win rate
- Risk analysis:
  - Drawdown curve
  - Historical VaR / CVaR
- Interactive dashboard with Streamlit + Plotly
- Optional Docker support

## Project Structure

```text
etf-strategy-backtesting/
├─ src/
│  ├─ data_loader.py
│  ├─ indicators.py
│  ├─ strategies.py
│  ├─ backtest.py
│  ├─ metrics.py
│  └─ app.py
├─ tests/
│  ├─ test_metrics.py
│  └─ test_strategies.py
├─ notebooks/
│  └─ quick_demo.ipynb  (optional)
├─ data/
├─ requirements.txt
├─ Dockerfile
├─ docker-compose.yml
└─ README.md
```

## Quick Start

### 1) Create environment

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
```

### 2) Install dependencies

```bash
pip install -r requirements.txt
```

### 3) Run Streamlit app

```bash
streamlit run src/app.py
```

Then open the shown local URL in your browser.

## Example Usage Ideas

- Compare SPY vs QQQ vs IWM from 2015–today
- Test SMA 20/100 crossover on different ETFs
- Inspect drawdowns during stress periods (e.g., 2020, 2022)
- Evaluate risk-adjusted returns, not only total return

## Next Improvements

- Add transaction costs/slippage
- Add monthly rebalancing portfolio engine
- Add benchmark-relative metrics (alpha, beta, information ratio)
- Add strategy parameter sweep page
- CI tests with GitHub Actions
