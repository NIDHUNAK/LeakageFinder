
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="LeakageFinder",
    page_icon="📊",
    layout="wide"
)

st.title("LeakageFinder")
st.subheader("Retail Loss Detection Dashboard")

# Load dataset
file_path = Path("data/supermart_grocery_sales.csv")

if file_path.exists():
    df = pd.read_csv(file_path)
else:
    st.warning("Please add the CSV file inside the data folder.")
    st.stop()

# Prepare data
df.columns = df.columns.str.strip()

df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce")
df["Profit"] = pd.to_numeric(df["Profit"], errors="coerce")
df["Discount"] = pd.to_numeric(df["Discount"], errors="coerce")
df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")

df = df.dropna(subset=["Sales", "Order Date"])

# Sidebar
st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Page",
    ["Overview", "Sales Analysis", "Discount Analysis"]
)

# Overview
if page == "Overview":

    st.header("Business Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Sales", f"₹{df['Sales'].sum():,.0f}")
    col2.metric("Total Profit", f"₹{df['Profit'].sum():,.0f}")
    col3.metric("Total Orders", f"{df['Order ID'].nunique():,}")
    col4.metric("Average Sales", f"₹{df['Sales'].mean():,.0f}")

    st.subheader("Category-wise Sales")

    category_sales = df.groupby(
        "Category", as_index=False
    )["Sales"].sum()

    fig = px.bar(
        category_sales,
        x="Category",
        y="Sales",
        title="Sales by Category"
    )

    st.plotly_chart(fig, use_container_width=True)

# Sales Analysis
elif page == "Sales Analysis":

    st.header("Sales Analysis")

    monthly_sales = (
        df.assign(
            Month=df["Order Date"].dt.to_period("M").astype(str)
        )
        .groupby("Month", as_index=False)["Sales"]
        .sum()
    )

    fig = px.line(
        monthly_sales,
        x="Month",
        y="Sales",
        markers=True,
        title="Monthly Sales Trend"
    )

    st.plotly_chart(fig, use_container_width=True)

    region_sales = df.groupby(
        "Region", as_index=False
    )["Sales"].sum()

    fig2 = px.bar(
        region_sales,
        x="Region",
        y="Sales",
        title="Region-wise Sales"
    )

    st.plotly_chart(fig2, use_container_width=True)

# Discount Analysis
elif page == "Discount Analysis":

    st.header("Discount Analysis")

    discount_data = df.groupby(
        "Category", as_index=False
    )["Discount"].mean()

    fig = px.bar(
        discount_data,
        x="Category",
        y="Discount",
        title="Average Discount by Category"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Dataset Preview")
    st.dataframe(df.head(20), use_container_width=True)
