from __future__ import annotations

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from data_loader import load_etf_data
from metrics import drawdown_series, summarize_performance
from strategies import signal_buy_and_hold, signal_rsi_mean_reversion, signal_sma_crossover
from backtest import run_backtest

st.set_page_config(page_title="ETF Strategy Backtesting", layout="wide")
st.title("ETF Strategy Backtesting & Analytics Platform")
st.caption("Beginner-friendly project for strategy testing and risk analytics")

with st.sidebar:
    st.header("Inputs")
    tickers_input = st.text_input("Tickers (comma-separated)", "SPY,QQQ")
    start_date = st.date_input("Start date", value=pd.to_datetime("2018-01-01"))
    end_date = st.date_input("End date", value=pd.to_datetime("today"))

    strategy_name = st.selectbox(
        "Strategy",
        ["Buy & Hold", "SMA Crossover", "RSI Mean Reversion"],
    )

    short_window = st.slider("SMA short window", min_value=5, max_value=100, value=20)
    long_window = st.slider("SMA long window", min_value=20, max_value=300, value=100)
    rsi_window = st.slider("RSI window", min_value=5, max_value=30, value=14)
    rsi_lower = st.slider("RSI lower threshold", min_value=10, max_value=40, value=30)
    rsi_upper = st.slider("RSI upper threshold", min_value=60, max_value=90, value=70)

if st.button("Run Backtest", type="primary"):
    tickers = [t.strip().upper() for t in tickers_input.split(",") if t.strip()]
    prices = load_etf_data(tickers, str(start_date), str(end_date))

    selected_ticker = st.selectbox("Select ETF for strategy backtest", prices.columns.tolist())
    px_series = prices[selected_ticker].dropna()

    if strategy_name == "Buy & Hold":
        signal = signal_buy_and_hold(px_series)
    elif strategy_name == "SMA Crossover":
        signal = signal_sma_crossover(px_series, short_window=short_window, long_window=long_window)
    else:
        signal = signal_rsi_mean_reversion(px_series, window=rsi_window, lower=rsi_lower, upper=rsi_upper)

    bt = run_backtest(px_series, signal)

    st.subheader(f"Equity Curve: {selected_ticker} - {strategy_name}")
    eq_fig = go.Figure()
    eq_fig.add_trace(go.Scatter(x=bt.index, y=bt["strategy_equity"], mode="lines", name="Strategy"))
    eq_fig.add_trace(go.Scatter(x=bt.index, y=bt["benchmark_equity"], mode="lines", name="Buy & Hold"))
    st.plotly_chart(eq_fig, use_container_width=True)

    st.subheader("Performance Metrics")
    metrics = summarize_performance(bt["strategy_equity"], bt["strategy_returns"])
    metrics_df = pd.DataFrame(metrics, index=["Value"]).T
    st.dataframe(metrics_df.style.format("{:.2%}"), use_container_width=True)

    st.subheader("Drawdown")
    dd = drawdown_series(bt["strategy_equity"])
    dd_fig = px.area(x=dd.index, y=dd.values, labels={"x": "Date", "y": "Drawdown"})
    st.plotly_chart(dd_fig, use_container_width=True)

    st.subheader("Portfolio Comparison (Price Normalized)")
    normalized = prices / prices.iloc[0]
    norm_fig = go.Figure()
    for col in normalized.columns:
        norm_fig.add_trace(go.Scatter(x=normalized.index, y=normalized[col], mode="lines", name=col))
    st.plotly_chart(norm_fig, use_container_width=True)
