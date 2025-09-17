import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

def title():
    st.set_page_config(page_title="Crypto & FX Price Forecaster", layout="wide")
    st.title("Crypto & FX Price Forecaster")
    st.markdown(
        """
        <div style='text-align: center; padding: 20px; background-color: #f0f2f6; border-radius: 10px;'>
            <h1 style='color: #2c3e50;'> Your investment assistant </h1>
            <p style='font-size:18px; color: #34495e;'> Make wise moves with Crypto & FX Price Forecaster</p>
        </div>
        """,
        unsafe_allow_html=True
    )

def get_analysis_type():
    options = ["None", "Crypto", "FX"]
    choice = st.radio("Please select the currency you want to work with: ", options, horizontal = True)
    return choice

   
def represent_output(df: pd.DataFrame, output: str, choice: str, prediction: int):
    label_map = {
        1: "an increase",
        0: "staying constant",
        -1: "a descrease"
    }
    label = label_map.get(prediction, "unknown")
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Recent Trend (Last 7 Days)")
        last_7 = df.tail(7).copy()

        if choice == "Crypto":
            y = last_7["price"]
            title = "Crypto Price (Last 7 Days)"
        else:
            y = last_7["Close"]
            title = "FX Close Price (Last 7 Days)"

        x = last_7.index

        fig, ax = plt.subplots()
        ax.plot(x, y, marker="o", linestyle="-")
        ax.set_title(title)
        ax.set_xlabel("Date")
        ax.set_ylabel("Value")
        plt.xticks(rotation=45)
        st.pyplot(fig)

    with col2:
        st.subheader("Explanation")
        st.markdown(f"The predicted trend is **{label}**")
        st.write(output)


def display_menu():
    st.markdown(
        """
        <style>
        .menu-title {
            font-size: 28px;
            font-weight: bold;
            color: #2E86C1;
        }
        .menu-subtitle {
            font-size: 18px;
            color: #566573;
        }
        .feature-box {
            background-color: #F4F6F7;
            padding: 15px;
            border-radius: 12px;
            margin-bottom: 15px;
            border: 1px solid #D5DBDB;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

    st.markdown('<div class="menu-title">📊 Crypto & FX Price Forecaster</div>', unsafe_allow_html=True)
    st.markdown('<div class="menu-subtitle">Your AI-powered assistant for understanding financial market trends.</div>', unsafe_allow_html=True)

    st.markdown("### 🚀 What can you do here?")
    st.markdown(
        """
        This tool helps you explore and analyze both **cryptocurrency** and **foreign exchange (FX)** markets, 
        combining traditional forecasting with AI-generated insights.  
        Whether you're a trader, student, or just curious — this dashboard makes trends easier to understand.
        """
    )

    st.markdown("### 🛠️ Features")
    st.markdown(
        """
        <div class="feature-box">💰 <b>Crypto Analysis</b>:  
        Choose a cryptocurrency (BTC, ETH, etc.) and compare it with your desired fiat currency.</div>

        <div class="feature-box">💱 <b>FX Market Analysis</b>:  
        Track foreign exchange pairs (USD/TRY, EUR/USD, etc.) with historical and recent data.</div>

        <div class="feature-box">📈 <b>Trend Forecasting</b>:  
        Predict whether the market is moving up, down, or staying steady — using machine learning.</div>

        <div class="feature-box">🧠 <b>Smart Explanations</b>:  
        AI (via LangChain + LLMs) explains *why* the model predicts a given trend, referencing volatility, volume, and averages.</div>

        <div class="feature-box">📊 <b>Visual Insights</b>:  
        Interactive charts to visualize the last 7 days of market data alongside predictions.</div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("### 🙌 How to use it?")
    st.markdown(
        """
        1. Pick your analysis type: **Crypto** or **FX**.  
        2. Select currencies you want to analyze.  
        3. Hit **Generate Answer** and view forecasts + explanations.  
        4. Explore recent charts to get a quick market overview.  
        """
    )

    st.info("💡 Tip: Explanations are powered by AI — think of them as a helpful assistant, not financial advice!")