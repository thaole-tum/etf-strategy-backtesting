from __future__ import annotations

import numpy as np
import pandas as pd

try:
    # Package context (e.g., tests importing src.strategies)
    from .indicators import rsi, sma
except ImportError:
    # Script context (e.g., streamlit run src/app.py)
    from indicators import rsi, sma


def signal_buy_and_hold(prices: pd.Series) -> pd.Series:
    signal = pd.Series(1.0, index=prices.index, name="signal")
    return signal


def signal_sma_crossover(prices: pd.Series, short_window: int = 20, long_window: int = 100) -> pd.Series:
    if short_window >= long_window:
        raise ValueError("short_window must be smaller than long_window")

    short_sma = sma(prices, short_window)
    long_sma = sma(prices, long_window)

    signal = (short_sma > long_sma).astype(float)
    return signal.fillna(0.0).rename("signal")


def signal_rsi_mean_reversion(prices: pd.Series, window: int = 14, lower: float = 30, upper: float = 70) -> pd.Series:
    rsi_values = rsi(prices, window=window)
    signal = pd.Series(np.nan, index=prices.index)

    signal[rsi_values < lower] = 1.0
    signal[rsi_values > upper] = 0.0
    signal = signal.ffill().fillna(0.0)
    return signal.rename("signal")
