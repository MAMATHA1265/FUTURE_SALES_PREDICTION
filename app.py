import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Future Sales Prediction", layout="wide")

st.title("Future Sales Prediction Dashboard")
st.write("Analyze historical sales and predicted future sales.")

import glob
import zipfile
import io

# Load files (handles double-zipped CSV)
outer_zip_path = glob.glob("*.zip")[0]
with zipfile.ZipFile(outer_zip_path, "r") as outer_z:
    inner_name = outer_z.namelist()[0]
    inner_bytes = outer_z.read(inner_name)
    if inner_name.endswith(".zip"):
        with zipfile.ZipFile(io.BytesIO(inner_bytes), "r") as inner_z:
            csv_name = inner_z.namelist()[0]
            sales = pd.read_csv(inner_z.open(csv_name), encoding="latin1")
    else:
        sales = pd.read_csv(io.BytesIO(inner_bytes), encoding="latin1")

forecast = pd.read_excel("Predicted_Future_Sales (2).xlsx")

st.sidebar.header("Filters")

# Historical sales overview
st.subheader("Historical Sales Data")
st.dataframe(sales.head())

st.subheader("Future Sales Forecast")
st.dataframe(forecast.head())

st.success("Dashboard data loaded successfully!")
st.write("Dataset Shape:", sales.shape)
st.write("Forecast Data Shape:", forecast.shape)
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
