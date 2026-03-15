import yfinance as yf
import pandas as pd

def load_stock_data(tickers, start, end):

    data = yf.download(tickers, start=start, end=end, auto_adjust=True)

    if isinstance(data.columns, pd.MultiIndex):
        data = data["Close"]

    return data