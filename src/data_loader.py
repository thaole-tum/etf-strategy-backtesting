from __future__ import annotations

import pandas as pd
import yfinance as yf


def load_etf_data(tickers: list[str], start: str, end: str) -> pd.DataFrame:
    """Load Adjusted Close prices for ETFs using yfinance."""
    if not tickers:
        raise ValueError("tickers list cannot be empty")

    raw = yf.download(
        tickers=tickers,
        start=start,
        end=end,
        auto_adjust=True,
        progress=False,
    )

    if raw.empty:
        raise ValueError("No data returned. Check tickers/date range.")

    if isinstance(raw.columns, pd.MultiIndex):
        if "Close" in raw.columns.get_level_values(0):
            prices = raw["Close"].copy()
        else:
            prices = raw.xs("Close", axis=1, level=0, drop_level=True)
    else:
        prices = raw.to_frame(name=tickers[0]) if len(tickers) == 1 else raw.copy()

    prices = prices.sort_index().ffill().dropna(how="all")
    return prices


def to_returns(prices: pd.DataFrame) -> pd.DataFrame:
    """Convert price series to daily percentage returns."""
    returns = prices.pct_change().dropna(how="all")
    return returns
