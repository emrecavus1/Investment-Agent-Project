import pandas as pd
import yfinance as yf

class FXFetcher:
    def __init__(self, symbol: str):
        self.symbol = symbol

    def get_fx_data(self, period: str = "1mo", interval: str = "1d"):
        df = yf.download(self.symbol, period=period, interval=interval)
        df.reset_index(inplace=True)
        df.rename(columns={"Date": "timestamp"}, inplace=True)
        df.set_index("timestamp", inplace=True)
        return df