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
@st.cache_data
def load_data():
    outer_zip_path = glob.glob("*.zip")[0]
    with zipfile.ZipFile(outer_zip_path, "r") as outer_z:
        inner_name = outer_z.namelist()[0]
        inner_bytes = outer_z.read(inner_name)
        if inner_name.endswith(".zip"):
            with zipfile.ZipFile(io.BytesIO(inner_bytes), "r") as inner_z:
                csv_name = inner_z.namelist()[0]
                sales_df = pd.read_csv(inner_z.open(csv_name), encoding="latin1")
        else:
            sales_df = pd.read_csv(io.BytesIO(inner_bytes), encoding="latin1")
    
    if "TotalPrice" not in sales_df.columns and {"Quantity", "UnitPrice"}.issubset(sales_df.columns):
        sales_df["TotalPrice"] = sales_df["Quantity"] * sales_df["UnitPrice"]
        
    forecast_df = pd.read_excel("Predicted_Future_Sales (2).xlsx")
    return sales_df, forecast_df

sales, forecast = load_data()

# Sidebar country filter
st.sidebar.header("Filters")
if "Country" in sales.columns:
    countries = ["All"] + sorted(sales["Country"].dropna().unique().tolist())
    selected_country = st.sidebar.selectbox("Select Country", countries)
    if selected_country != "All":
        sales = sales[sales["Country"] == selected_country]

# 1. KPI Summary Cards
total_revenue = sales["TotalPrice"].sum()
total_orders = sales["InvoiceNo"].nunique() if "InvoiceNo" in sales.columns else len(sales)
predicted_total = forecast.iloc[:, 1].sum()

kpi1, kpi2, kpi3 = st.columns(3)
kpi1.metric("Total Historical Revenue", f"£{total_revenue:,.2f}")
kpi2.metric("Total Unique Orders", f"{total_orders:,}")
kpi3.metric("31-Day Predicted Sales", f"£{predicted_total:,.2f}")

st.divider()

# 2. Trend Charts
col1, col2 = st.columns(2)

with col1:
    st.subheader("Historical Sales Trend")
    sales_plot = sales.copy()
    sales_plot["InvoiceDate"] = pd.to_datetime(sales_plot["InvoiceDate"], errors="coerce")
    monthly_sales = sales_plot.dropna(subset=["InvoiceDate"]).set_index("InvoiceDate")["TotalPrice"].resample("ME").sum()

    fig1, ax1 = plt.subplots(figsize=(6, 4))
    ax1.plot(monthly_sales.index, monthly_sales.values, marker="o", color="#1f77b4")
    ax1.set_title("Monthly Historical Sales")
    ax1.set_xlabel("Date")
    ax1.set_ylabel("Sales (£)")
    plt.xticks(rotation=45)
    plt.tight_layout()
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
    ax2.set_ylabel("Predicted Sales (£)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    st.pyplot(fig2)

# 3. Top 10 Products Chart
if "Description" in sales.columns:
    st.subheader("Top 10 Products by Revenue")
    top_products = (
        sales.groupby("Description")["TotalPrice"]
        .sum()
        .sort_values(ascending=True)
        .tail(10)
    )
    fig3, ax3 = plt.subplots(figsize=(10, 4))
    ax3.barh(top_products.index, top_products.values, color="#ff7f0e")
    ax3.set_xlabel("Total Revenue (£)")
    ax3.set_title("Top 10 Best-Selling Products")
    plt.tight_layout()
    st.pyplot(fig3)

# 4. Data Tables
with st.expander("View Raw Data Tables"):
    st.subheader("Historical Sales Data (Preview)")
    st.dataframe(sales.head(10))
    st.subheader("Future Sales Forecast")
    st.dataframe(forecast)
