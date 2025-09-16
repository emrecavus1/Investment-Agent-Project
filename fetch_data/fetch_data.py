from fetch_data.crypto import CryptoFetcher
from fetch_data.fx import FXFetcher

class DataFetcher:
    def __init__(self, input_type):
        self.input_type = input_type

    def fetch(self, symbol, vs_currency):
        input_type = self.input_type
        if input_type == "Crypto":
            try:
                crypto = CryptoFetcher(symbol=symbol, vs_currency=vs_currency)
                prices = crypto.get_crypto_data()
                return prices
            except Exception as e:
                print(f"[ERROR] Failed to fetch crypto data for {symbol}/{vs_currency}: {e}")
                return None
            
        else:
            try:
                fx = FXFetcher(symbol=symbol)
                df = fx.get_fx_data()
                return df
            except Exception as e:
                print(f"[ERROR] Failed to fetch FX data for {symbol}: {e}")
                return None