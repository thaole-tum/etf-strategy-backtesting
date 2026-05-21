from __future__ import annotations

import numpy as np
import pandas as pd


def cagr(equity: pd.Series, periods_per_year: int = 252) -> float:
    n = len(equity)
    if n < 2:
        return np.nan
    years = n / periods_per_year
    if years <= 0:
        return np.nan
    return (equity.iloc[-1] / equity.iloc[0]) ** (1 / years) - 1


def annualized_volatility(returns: pd.Series, periods_per_year: int = 252) -> float:
    return returns.std() * np.sqrt(periods_per_year)


def sharpe_ratio(returns: pd.Series, risk_free_rate: float = 0.0, periods_per_year: int = 252) -> float:
    rf_daily = risk_free_rate / periods_per_year
    excess = returns - rf_daily
    vol = excess.std()
    if vol == 0 or np.isnan(vol):
        return np.nan
    return (excess.mean() / vol) * np.sqrt(periods_per_year)


def max_drawdown(equity: pd.Series) -> float:
    running_max = equity.cummax()
    dd = equity / running_max - 1
    return dd.min()


def drawdown_series(equity: pd.Series) -> pd.Series:
    running_max = equity.cummax()
    return equity / running_max - 1


def win_rate(returns: pd.Series) -> float:
    valid = returns.dropna()
    if valid.empty:
        return np.nan
    return (valid > 0).mean()


def var_cvar(returns: pd.Series, alpha: float = 0.05) -> tuple[float, float]:
    valid = returns.dropna()
    if valid.empty:
        return (np.nan, np.nan)

    var = valid.quantile(alpha)
    cvar = valid[valid <= var].mean()
    return float(var), float(cvar)


def summarize_performance(equity: pd.Series, returns: pd.Series) -> dict[str, float]:
    var_95, cvar_95 = var_cvar(returns, alpha=0.05)
    return {
        "Total Return": equity.iloc[-1] / equity.iloc[0] - 1,
        "CAGR": cagr(equity),
        "Annual Volatility": annualized_volatility(returns),
        "Sharpe": sharpe_ratio(returns),
        "Max Drawdown": max_drawdown(equity),
        "Win Rate": win_rate(returns),
        "VaR 95%": var_95,
        "CVaR 95%": cvar_95,
    }
