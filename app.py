import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import glob
import zipfile
import io

st.set_page_config(page_title="Future Sales Prediction", layout="wide")

st.title("Future Sales Prediction Dashboard")
st.write("Analyze historical sales and predicted future sales.")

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

# Sidebar country filter
st.sidebar.header("Filters")
if "Country" in sales.columns:
    countries = ["All"] + sorted(sales["Country"].dropna().unique().tolist())
    selected_country = st.sidebar.selectbox("Select Country", countries)
    if selected_country != "All":
        sales = sales[sales["Country"] == selected_country]

# Data tables
st.subheader("Historical Sales Data")
st.dataframe(sales.head())

st.subheader("Future Sales Forecast")
st.dataframe(forecast.head())

st.success("Dashboard data loaded successfully!")
st.write("Dataset Shape:", sales.shape)
st.write("Forecast Data Shape:", forecast.shape)

# Charts section
col1, col2 = st.columns(2)

with col1:
    st.subheader("Historical Sales Trend")
    sales_plot = sales.copy()
    sales_plot["InvoiceDate"] = pd.to_datetime(sales_plot["InvoiceDate"], errors="coerce")
    if "TotalPrice" not in sales_plot.columns and {"Quantity", "UnitPrice"}.issubset(sales_plot.columns):
        sales_plot["TotalPrice"] = sales_plot["Quantity"] * sales_plot["UnitPrice"]
    monthly_sales = sales_plot.dropna(subset=["InvoiceDate"]).set_index("InvoiceDate")["TotalPrice"].resample("ME").sum()

    fig1, ax1 = plt.subplots(figsize=(6, 4))
    ax1.plot(monthly_sales.index, monthly_sales.values, marker="o", color="#1f77b4")
    ax1.set_title("Monthly Historical Sales")
    ax1.set_xlabel("Date")
    ax1.set_ylabel("Sales")
    plt.xticks(rotation=45)
    st.pyplot(fig1)

with col2:
    st.subheader("Predicted Future Sales")
    forecast_plot = forecast.copy()
    date_col = forecast_plot.columns[0]
    val_col = forecast_plot.columns[1]
    forecast_plot[date_col] = pd.to_datetime(forecast_plot[date_col], errors="coerce")

    fig2, ax2 = plt.subplots(figsize=(6, 4))
    ax2.plot(forecast_plot[date_col], forecast_plot[val_col], marker="o", color="#2ca02c")
    ax2.set_title("Future Sales Forecast")
    ax2.set_xlabel("Date")
    ax2.set_ylabel("Predicted Sales")
    plt.xticks(rotation=45)
    st.pyplot(fig2)
