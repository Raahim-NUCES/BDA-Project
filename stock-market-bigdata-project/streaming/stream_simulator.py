import pandas as pd
import time

DATA_PATH = "./data/raw_stock_data.csv"

def stream_stock(stock_name, delay=2, chunk_size=200):
    for chunk in pd.read_csv(DATA_PATH, chunksize=chunk_size):
        filtered = chunk[chunk["StockName"] == stock_name]

        for _, row in filtered.iterrows():
            yield {
                "Date": row["Date"],
                "Close": row["Close"]
            }
            time.sleep(delay)