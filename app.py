import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Future Sales Prediction", layout="wide")

st.title("Future Sales Prediction Dashboard")
st.write("Analyze historical sales and predicted future sales.")

# Load files
sales = pd.read_csv("Online_Retail_Cleaned.zip.zip",compression="zip")
forecast = pd.read_excel("predicted future sales(2).xlsx")

st.sidebar.header("Filters")

# Historical sales overview
st.subheader("Historical Sales Data")
st.dataframe(sales.head())

st.subheader("Future Sales Forecast")
st.dataframe(forecast.head())

st.success("Dashboard data loaded successfully!")
# Load cleaned CSV from ZIP file
with zipfile.ZipFile("online retail cleaned.zip", "r") as z:
    csv_file = [f for f in z.namelist() if f.endswith(".csv")][0]
    sales = pd.read_csv(z.open(csv_file))

st.subheader("Historical Sales Data")
st.dataframe(sales.head())

st.write("Dataset Shape:", sales.shape)
# Load predicted future sales
forecast = pd.read_excel("predicted future sales.xlsx")

st.subheader("Predicted Future Sales")
st.dataframe(forecast.head())

st.write("Forecast Data Shape:", forecast.shape)
