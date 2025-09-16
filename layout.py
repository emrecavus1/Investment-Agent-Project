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

   
    
