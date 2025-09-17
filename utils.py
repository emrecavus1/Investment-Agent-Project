import numpy as np
import pandas as pd
import requests
import streamlit as st

@st.cache_data(ttl=86400) 
def get_all_crypto_ids():
    # This is an API call to get Crypto types
    url = "https://api.coingecko.com/api/v3/coins/list?include_platform=false"
    resp = requests.get(url, timeout=10)
    if resp.ok:
        data = resp.json()
        return sorted([coin["id"] for coin in data])  
    return []


@st.cache_data(ttl=86400)
def get_all_fiat_codes():
    url = "https://api.coingecko.com/api/v3/simple/supported_vs_currencies"
    resp = requests.get(url, timeout=10)
    if resp.ok:
        return sorted(resp.json()) 
    return []



def preprocess_data(df: pd.DataFrame, choice: str, threshold: float = 0.001):

    # This function handles the feature engineering before going on with the regression models
    
    df = df.copy()
    
    if choice == "Crypto":
        if not {"price", "market_cap", "volume"}.issubset(df.columns):
            raise ValueError("Crypto dataframe must include price, market_cap, volume")
        
        # Log returns
        # Stabilized variances in prices, closer to 0, much easier to model
        df["log_return"] = np.log(df["price"] / df["price"].shift(1))
        
        # Moving averages
        # For the last week
        df["ma7"] = df["price"].rolling(window=7).mean()
        # For the last 3 weeks
        df["ma21"] = df["price"].rolling(window=21).mean()
        # Captures trend direction
        
        # Volatility (rolling std of log returns)
        df["volatility"] = df["log_return"].rolling(window=7).std()
        # Measures uncertainity/risk in price moves
        
        # RSI (Relative Strength Index, 14-day)
        delta = df["price"].diff()
        gain = delta.clip(lower=0)   # keep positive differences
        loss = -delta.clip(upper=0)  # keep negative differences (as positive values)
        avg_gain = pd.Series(gain).rolling(window=14).mean()
        avg_loss = pd.Series(loss).rolling(window=14).mean()
        rs = avg_gain / (avg_loss + 1e-10)
        df["rsi"] = 100 - (100 / (1 + rs))
        # if rsi > 70 -> Overbought (possible reversal down)
        # if rsi < 30 -> Oversold (possible reversal up)


        #To detect the trends
        future = df["price"].shift(-1)
        delta = (future - df["price"]) / df["price"]
        df["trend_label"] = np.where(delta > threshold, 1,
                     np.where(delta >= 0, 0, -1))
        
    else:  
        required_cols = {"Open", "High", "Low", "Close"}
        if not required_cols.issubset(df.columns.get_level_values(0)):
            raise ValueError("FX dataframe must include Open, High, Low, Close")
        
        # Drop multiindex if exists
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = [col[0] for col in df.columns]
        
        # Log returns
        # Stabilized variances in prices, closer to 0, much easier to model
        df["log_return"] = np.log(df["Close"] / df["Close"].shift(1))
        
        # Moving averages
        # For the last week
        df["ma7"] = df["Close"].rolling(window=7).mean()
        # For the last 3 weeks
        df["ma21"] = df["Close"].rolling(window=21).mean()
         # Captures trend direction
        
        # Volatility (rolling std of log returns)
        df["volatility"] = df["log_return"].rolling(window=7).std()
        # Measures uncertainity/risk in price moves
        
        # RSI (14-day)
        delta = df["Close"].diff()
        gain = delta.clip(lower=0)   # keep positive differences
        loss = -delta.clip(upper=0)  # keep negative differences (as positive values)
        avg_gain = pd.Series(gain).rolling(window=14).mean()
        avg_loss = pd.Series(loss).rolling(window=14).mean()
        rs = avg_gain / (avg_loss + 1e-10)
        df["rsi"] = 100 - (100 / (1 + rs))
        # if rsi > 70 -> Overbought (possible reversal down)
        # if rsi < 30 -> Oversold (possible reversal up)
        
        #To detect the trends
        future = df["Close"].shift(-1)
        delta = (future - df["Close"]) / df["Close"]
        df["trend_label"] = np.where(delta > threshold, 1,
                     np.where(delta >= 0, 0, -1))
    df.dropna(how="all", inplace=True)

    
    return df



