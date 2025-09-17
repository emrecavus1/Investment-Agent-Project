# Investment Agent Project

## Overview
The Crypto & FX Price Forecaster is a Streamlit-based application designed to analyze and forecast market trends for both cryptocurrencies and foreign exchange (FX) pairs. It combines machine learning models with large language model (LLM) explanations to provide users with both predictions and interpretable insights.

## Features
- **Cryptocurrency Analysis**  
  Select from popular crypto assets (e.g., BTC, ETH) and compare them against fiat currencies.

- **Foreign Exchange (FX) Analysis**  
  Explore historical and recent data for currency pairs such as USD/TRY or EUR/USD.

- **Trend Forecasting**  
  Predict whether a market trend is increasing, constant, or decreasing using machine learning.

- **Explanations with LLMs**  
  AI-generated explanations clarify why a particular trend is predicted, referencing features such as moving averages, volatility, log returns, and trading volume.

- **Visualizations**  
  Charts display the last 7 days of market data alongside model predictions and explanations.

## How to use
**1. Clone this repository using the following command in the Terminal**
```bash
git clone https://github.com/emrecavus1/Investment-Agent-Project.git
```

**2. Install the requirements**
```bash
pip install -r requirements.txt
```

**3. Create an .env and paste your OpenAI Key**
```bash
touch .env
# After creating, in the .env file paste this: 
OPENAI_API_KEY=YOUR_API_KEY
```
**4. Start the Application**
```bash
streamlit run app.py
```

