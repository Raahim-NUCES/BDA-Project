# Real-Time Stock Market Analysis & Prediction  
(Big Data Analytics Project)

## Project Overview
- Big Data Analytics project for stock market analysis
- Uses Kafka-style streaming simulation (local)
- Performs historical analysis and price prediction
- Built using open-source tools only

## Objectives
- Simulate real-time stock data streaming
- Analyze historical stock prices
- Predict future stock prices using ML models
- Visualize results using an interactive dashboard
- Demonstrate Big Data concepts (volume, velocity, analytics)

## Dataset
- Source: Kaggle (free public dataset)
- Size: ~82,000 records (~9 MB)
- Contains multiple companies and stock tickers
- Columns: Date, Open, High, Low, Close, Volume, StockName

## Big Data Justification
- Volume: Large historical dataset
- Velocity: Kafka-style micro-batch streaming simulation
- Variety: Multiple stocks with numerical and categorical data

## Features
- Real-time auto-updating stock price stream
- Rolling window of latest prices
- Historical analysis with filters:
  - Last 10 days
  - 1 month
  - 6 months
  - 1 year
  - MAX
- Stock price prediction for next 30 days
- Multiple prediction models comparison

## Models Used
- ARIMA (time-series forecasting)
- Linear Regression
- Random Forest Regressor

## Tools & Technologies
- Python
- Pandas, NumPy
- Streamlit
- Plotly
- Scikit-learn
- Statsmodels

## Project Structure
- data/ → Kaggle dataset
- streaming/ → Kafka-style stream simulation
- models/ → ML and forecasting logic
- app/ → Streamlit dashboard
- notebooks/ → Exploratory analysis
- README.md, requirements.txt

## How to Run
- Install dependencies:
  - `pip install -r requirements.txt`
- Place dataset in:
  - `data/raw_stock_data.csv`
- Run dashboard:
  - `streamlit run app/dashboard.py`

## Results
- Successful real-time streaming simulation
- Interactive historical analysis
- 30-day stock price forecasts
- Clear comparison of ML models

## Future Enhancements
- Integrate real Apache Kafka
- Add Spark Structured Streaming
- Include model accuracy metrics
- Deploy using Docker

## Academic Note
- Project developed for educational purposes
- Uses only free datasets and open-source tools