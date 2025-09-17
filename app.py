from explanation import generate_explanation
from fetch_data.fetch_data import DataFetcher
from forecast.model import ForecastModel
from layout import display_menu, get_analysis_type, represent_output, title
from utils import get_all_crypto_ids, get_all_fiat_codes, preprocess_data
import streamlit as st

title()
choice = get_analysis_type()
st.session_state.choice = choice

currencies = get_all_fiat_codes()

if choice == "None":
    display_menu()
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
            with st.spinner("Generating answer..."):
                df = client.fetch(symbol=symbol, vs_currency=vs_currency)
                if df is None or df.empty:
                    st.warning("No results found, try different combinations")
                else:
                    df = preprocess_data(df, choice)
                    # Extracting the last row, as it will be used to predict the trend
                    df_train = df.iloc[:-1].copy()
                    X_future = df.iloc[[-1]].copy()
                    model = ForecastModel(df=df_train, choice=choice)
                    model.train_model()
                    prediction = model.predict(X_future.drop(columns=["trend_label", "price"]))
                    output = generate_explanation(prediction=prediction[0], last_row=X_future)
                    represent_output(df, output, choice, prediction[0])
    else:
        col1, col2 = st.columns(2)
        with col1:
            currency = st.selectbox("Please select an FX currency: ", currencies)
        with col2:
            vs_currency = st.selectbox("Please select an FX currency to be compared against", currencies)
        symbol = f"{currency.upper()}{vs_currency.upper()}=X"
        button = st.button("Generate answer")
        if button:
            with st.spinner("Generating answer..."):
                df = client.fetch(symbol=symbol, vs_currency=vs_currency)
                if df is None or df.empty:
                    st.warning("No results found, try different combinations")
                else: 
                    df = preprocess_data(df, choice)
                    # Extracting the last row, as it will be used to predict the trend
                    df_train = df.iloc[:-1].copy()
                    X_future = df.iloc[[-1]].copy()
                    model = ForecastModel(df=df, choice=choice)
                    model.train_model()
                    prediction = model.predict(X_future.drop(columns=["trend_label", "Open", "Close", "High", "Low"]))
                    output = generate_explanation(prediction=prediction[0], last_row=X_future)
                    represent_output(df, output, choice, prediction[0])
                