import pandas as pd
from pycoingecko import CoinGeckoAPI

class CryptoFetcher:
    def __init__(self, symbol: str, vs_currency: str):
        self.connection = CoinGeckoAPI()
        self.symbol = symbol
        self.vs_currency = vs_currency

    def get_crypto_data(self, days: int = 30):
        data = self.connection.get_coin_market_chart_by_id(id=self.symbol, vs_currency=self.vs_currency, days=days)
        prices = pd.DataFrame(data['prices'], columns=["timestamp", "price"])
        prices["timestamp"] = pd.to_datetime(prices["timestamp"], unit="ms")
        prices.set_index("timestamp", inplace=True)
        return prices