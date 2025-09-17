from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
import pandas as pd
import os

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
def generate_explanation(prediction: int, last_row: pd.DataFrame):
    label_map = {
        1: "increase",
        0: "constant",
        -1: "descrease"
    }
    label = label_map.get(prediction, "unknown")

    # Convert last row to dictionary
    feature_dict = last_row.to_dict(orient="records")[0]

    # Define prompt
    explanation_prompt = ChatPromptTemplate.from_template("""
    You are a financial analyst. Based on the following features:
    {features}

    The predicted trend label is: {label}

    Explain in plain language why the trend is {label}. 
    Focus on the role of features like moving averages, volatility, returns, and volume. 
    Be concise but insightful (3–5 sentences).
    In your explanation, make sure to make critical features bold to increase readability.                                                    
                                                          
    In another pharagraph, considering the {label}, give 2-3 sentence investment tips and explain what is the optimal behaviour. Make sure to give it a subheader called Investment Tips.
    """)

    # Initialize LLM (adjust model as needed)
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7, api_key=api_key)

    # Run chain
    chain = explanation_prompt | llm
    explanation = chain.invoke({"features": feature_dict, "label": label}).content

    return explanation