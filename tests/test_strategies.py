from src.strategies import signal_sma_crossover
import pandas as pd


def test_sma_crossover_returns_binary_signal():
    prices = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 10] * 20)
    signal = signal_sma_crossover(prices, short_window=5, long_window=20)
    assert set(signal.dropna().unique()).issubset({0.0, 1.0})
