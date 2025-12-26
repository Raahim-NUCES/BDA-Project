import pandas as pd
import streamlit as st
import numpy as np
from statsmodels.tsa.arima.model import ARIMA
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
import plotly.graph_objects as go

DATA_PATH = "./data/raw_stock_data.csv"

def run_forecasting():
    st.subheader("Stock Price Prediction (Next 30 Days)")

    df = pd.read_csv(DATA_PATH)
    df["Date"] = pd.to_datetime(df["Date"])

    stock = st.selectbox("Select Stock", sorted(df["StockName"].unique()))
    stock_df = df[df["StockName"] == stock].copy()

    stock_df.sort_values("Date", inplace=True)
    close_prices = stock_df["Close"].values

    steps = 30

    # ARIMA
    arima_model = ARIMA(close_prices, order=(3,1,2))
    arima_fit = arima_model.fit()
    arima_pred = arima_fit.forecast(steps=steps)

    # Linear Regression
    stock_df["Time"] = range(len(stock_df))
    X = stock_df[["Time"]]
    y = stock_df["Close"]

    lr = LinearRegression()
    lr.fit(X, y)

    future_time = pd.DataFrame({"Time": range(len(stock_df), len(stock_df)+steps)})
    lr_pred = lr.predict(future_time)

    # Random Forest
    rf = RandomForestRegressor(n_estimators=100)
    rf.fit(X, y)
    rf_pred = rf.predict(future_time)

    forecast_df = pd.DataFrame({
        "Day": range(1, steps+1),
        "ARIMA": arima_pred,
        "Linear Regression": lr_pred,
        "Random Forest": rf_pred
    })

    st.write("Forecast Table")
    st.dataframe(forecast_df)

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        y=close_prices[-60:], mode="lines", name="Historical"
    ))
    fig.add_trace(go.Scatter(
        y=arima_pred, mode="lines", name="ARIMA Forecast"
    ))
    fig.add_trace(go.Scatter(
        y=lr_pred, mode="lines", name="Linear Regression Forecast"
    ))
    fig.add_trace(go.Scatter(
        y=rf_pred, mode="lines", name="Random Forest Forecast"
    ))

    fig.update_layout(title=f"{stock} – 30 Day Price Forecast")

    st.plotly_chart(fig, use_container_width=True)