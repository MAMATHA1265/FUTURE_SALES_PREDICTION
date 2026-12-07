import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Future Sales Prediction", layout="wide")

st.title("Future Sales Prediction Dashboard")
st.write("Analyze historical sales and predicted future sales.")

# Load files
sales = pd.read_csv("online retail cleaned.csv")
forecast = pd.read_excel("predicted future sales.xlsx")

st.sidebar.header("Filters")

# Historical sales overview
st.subheader("Historical Sales Data")
st.dataframe(sales.head())

st.subheader("Future Sales Forecast")
st.dataframe(forecast.head())

st.success("Dashboard data loaded successfully!")
