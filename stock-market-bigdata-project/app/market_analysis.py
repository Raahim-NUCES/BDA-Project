import pandas as pd
import streamlit as st
from plot_utils import line_chart
from datetime import datetime, timedelta

DATA_PATH = "./data/raw_stock_data.csv"

def run_market_analysis():
    st.subheader("Historical Stock Analysis")

    df = pd.read_csv(DATA_PATH)
    df["Date"] = pd.to_datetime(df["Date"])

    stock = st.selectbox("Select Stock", sorted(df["StockName"].unique()))

    range_option = st.radio(
        "Select Time Range",
        ["Last 10 Days", "1 Month", "6 Months", "1 Year", "MAX"],
        horizontal=True
    )

    end_date = df["Date"].max()

    if range_option == "Last 10 Days":
        start_date = end_date - timedelta(days=10)
    elif range_option == "1 Month":
        start_date = end_date - timedelta(days=30)
    elif range_option == "6 Months":
        start_date = end_date - timedelta(days=180)
    elif range_option == "1 Year":
        start_date = end_date - timedelta(days=365)
    else:
        start_date = df["Date"].min()

    filtered = df[
        (df["StockName"] == stock) &
        (df["Date"] >= start_date)
    ]

    st.write("Filtered Data")
    st.dataframe(filtered.tail(20))

    fig = line_chart(
        filtered["Date"],
        filtered["Close"],
        f"{stock} Closing Prices",
        "Date",
        "Price"
    )

    st.plotly_chart(fig, use_container_width=True)