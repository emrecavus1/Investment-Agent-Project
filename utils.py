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

