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
        market_caps = pd.DataFrame(data['market_caps'], columns=["timestamp", "market_cap"])
        volumes = pd.DataFrame(data['total_volumes'], columns=["timestamp", "volume"])

        df = prices.merge(market_caps, on="timestamp").merge(volumes, on="timestamp")
        df["timestamp"] = pd.to_datetime(prices["timestamp"], unit="ms")
        df.set_index("timestamp", inplace=True)
        return df