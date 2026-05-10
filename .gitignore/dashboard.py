import streamlit as st
import pandas as pd

st.title("Stock Market Data Analyzer")

df = pd.read_csv("data/stock_data.csv")

st.write(df.head())

st.line_chart(df['Close'])