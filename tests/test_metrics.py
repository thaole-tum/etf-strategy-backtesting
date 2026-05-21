from src.metrics import cagr, max_drawdown
import pandas as pd


def test_cagr_positive_growth():
    eq = pd.Series([100, 110, 121])
    assert cagr(eq, periods_per_year=1) > 0


def test_max_drawdown():
    eq = pd.Series([100, 120, 90, 95, 130])
    dd = max_drawdown(eq)
    assert round(dd, 2) == -0.25
