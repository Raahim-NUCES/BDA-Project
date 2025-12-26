import pandas as pd
import numpy as np
from statsmodels.tsa.arima.model import ARIMA
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor

DATA_PATH = "./data/raw_stock_data.csv"

def load_data():
    df = pd.read_csv(DATA_PATH)
    df["Date"] = pd.to_datetime(df["Date"])
    return df

def train_arima(data, steps=10):
    model = ARIMA(data["Close"], order=(3, 1, 2))
    model_fit = model.fit()
    forecast = model_fit.forecast(steps=steps)
    return forecast

def train_linear_regression(data, steps=10):
    data["Time"] = range(len(data))
    X = data[["Time"]]
    y = data["Close"]

    model = LinearRegression()
    model.fit(X, y)

    future_time = pd.DataFrame({"Time": range(len(data), len(data) + steps)})
    return model.predict(future_time)

def train_random_forest(data, steps=10):
    data["Time"] = range(len(data))
    X = data[["Time"]]
    y = data["Close"]

    model = RandomForestRegressor(n_estimators=100)
    model.fit(X, y)

    future_time = pd.DataFrame({"Time": range(len(data), len(data) + steps)})
    return model.predict(future_time)

if __name__ == "__main__":
    df = load_data()

    arima_pred = train_arima(df)
    lr_pred = train_linear_regression(df)
    rf_pred = train_random_forest(df)

    print("ARIMA Forecast:", arima_pred.values)
    print("Linear Regression Forecast:", lr_pred)
    print("Random Forest Forecast:", rf_pred)