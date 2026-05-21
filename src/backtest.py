from __future__ import annotations

import pandas as pd


def run_backtest(
    prices: pd.Series,
    signal: pd.Series,
    initial_capital: float = 10_000,
) -> pd.DataFrame:
    """Run single-asset long/flat backtest with 1-day signal lag."""
    if prices.empty:
        raise ValueError("prices cannot be empty")

    aligned_signal = signal.reindex(prices.index).ffill().fillna(0.0)

    returns = prices.pct_change().fillna(0.0)

    # Shift signal by 1 day to reduce look-ahead bias.
    position = aligned_signal.shift(1).fillna(0.0)
    strategy_returns = position * returns

    equity_curve = (1 + strategy_returns).cumprod() * initial_capital
    benchmark_curve = (1 + returns).cumprod() * initial_capital

    out = pd.DataFrame(
        {
            "price": prices,
            "returns": returns,
            "signal": aligned_signal,
            "position": position,
            "strategy_returns": strategy_returns,
            "strategy_equity": equity_curve,
            "benchmark_equity": benchmark_curve,
        }
    )
    return out


def equal_weight_portfolio(returns: pd.DataFrame) -> pd.Series:
    """Simple equal-weight portfolio returns across all columns."""
    if returns.empty:
        raise ValueError("returns cannot be empty")

    weights = 1 / returns.shape[1]
    return returns.mean(axis=1) * returns.shape[1] * weights
