from fetch_data.fetch_data import DataFetcher
from layout import get_analysis_type, title
from utils import get_all_crypto_ids, get_all_fiat_codes, preprocess_data
import streamlit as st

title()
choice = get_analysis_type()
st.session_state.choice = choice

currencies = get_all_fiat_codes()

if choice == "None":
    st.markdown("Additional Features will come here...")
else:
    client = DataFetcher(input_type=choice)
    if choice == "Crypto":
        crypto_ids = get_all_crypto_ids()
        col1, col2 = st.columns(2)
        with col1:
            symbol = st.selectbox("Please select a Crypto currency: ", crypto_ids)
        with col2:
            vs_currency = st.selectbox("Please select an FX currency to be compared against", currencies)
        button = st.button("Generate answer")
        if button:
            df = client.fetch(symbol=symbol, vs_currency=vs_currency)
            if df is None or df.empty:
                st.warning("No results found, try different combinations")
            else:
                df = preprocess_data(df, choice)
    else:
        col1, col2 = st.columns(2)
        with col1:
            currency = st.selectbox("Please select an FX currency: ", currencies)
        with col2:
            vs_currency = st.selectbox("Please select an FX currency to be compared against", currencies)
        symbol = f"{currency.upper()}{vs_currency.upper()}=X"
        button = st.button("Generate answer")
        if button:
            df = client.fetch(symbol=symbol, vs_currency=vs_currency)
            if df is None or df.empty:
                st.warning("No results found, try different combinations")
            else: 
                df = preprocess_data(df, choice)