import streamlit as st
from market_analysis import run_market_analysis
from price_forecasting import run_forecasting
import pandas as pd
import plotly.graph_objects as go
import time

DATA_PATH = "./data/raw_stock_data.csv"

st.set_page_config(page_title="Stock Trading Analytics", layout="wide")

st.title("Real-Time Stock Stream & Prediction")

menu = st.sidebar.radio(
    "Trading App",
    ["Real-Time Stream", "Stock Analysis", "Stock Prediction"]
)

# REAL-TIME STREAM
if menu == "Real-Time Stream":
    df = pd.read_csv(DATA_PATH)
    df["Date"] = pd.to_datetime(df["Date"])

    stock = st.selectbox("Select Stock", sorted(df["StockName"].unique()))

    placeholder = st.empty()
    window = []

    stock_df = df[df["StockName"] == stock].tail(200)

    for _, row in stock_df.iterrows():
        window.append(row["Close"])
        window = window[-30:]

        fig = go.Figure()
        fig.add_trace(go.Scatter(y=window, mode="lines", name="Last 30 Prices"))

        placeholder.plotly_chart(fig, use_container_width=True)

        st.metric("Latest Price", f"${row['Close']:.2f}")
        st.metric("Predicted Next Price", f"${row['Close'] * 1.01:.2f}")

        time.sleep(1)

# STOCK ANALYSIS
elif menu == "Stock Analysis":
    run_market_analysis()

# STOCK PREDICTION
elif menu == "Stock Prediction":
    run_forecasting()