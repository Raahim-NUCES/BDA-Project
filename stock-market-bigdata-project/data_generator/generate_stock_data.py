import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

np.random.seed(42)

def generate_stock_data(days=3650):
    dates = [datetime.today() - timedelta(days=i) for i in range(days)]
    dates.reverse()

    price = 100
    data = []

    for date in dates:
        open_price = price + np.random.uniform(-2, 2)
        close_price = open_price + np.random.uniform(-3, 3)
        high_price = max(open_price, close_price) + np.random.uniform(0, 2)
        low_price = min(open_price, close_price) - np.random.uniform(0, 2)
        volume = np.random.randint(100000, 500000)

        data.append([
            date.strftime("%Y-%m-%d"),
            round(open_price, 2),
            round(high_price, 2),
            round(low_price, 2),
            round(close_price, 2),
            volume
        ])

        price = close_price

    df = pd.DataFrame(data, columns=["Date", "Open", "High", "Low", "Close", "Volume"])
    return df


if __name__ == "__main__":
    os.makedirs("./data", exist_ok=True)
    df = generate_stock_data()
    df.to_csv("./data/stock_data.csv", index=False)
    print("Stock data generated successfully → data/stock_data.csv")