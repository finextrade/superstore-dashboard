import streamlit as st
import pandas as pd
import plotly.express as px

# -----------------------------
# Load Data
# -----------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("Sample - Superstore.csv", encoding="latin1")
    df["Order Date"] = pd.to_datetime(df["Order Date"])
    df["Year"] = df["Order Date"].dt.year
    return df

df = load_data()

# -----------------------------
# Sidebar Filters
# -----------------------------
st.sidebar.header("Filters")

years = st.sidebar.multiselect(
    "Select Year",
    options=sorted(df["Year"].unique()),
    default=sorted(df["Year"].unique())
)

regions = st.sidebar.multiselect(
    "Select Region",
    options=df["Region"].unique(),
    default=df["Region"].unique()
)

categories = st.sidebar.multiselect(
    "Select Category",
    options=df["Category"].unique(),
    default=df["Category"].unique()
)

# Apply filters
filtered_df = df[
    (df["Year"].isin(years)) &
    (df["Region"].isin(regions)) &
    (df["Category"].isin(categories))
]

# -----------------------------
# Dashboard Title
# -----------------------------
st.title("📈 Superstore Interactive Dashboard")

# -----------------------------
# KPI Metrics
# -----------------------------
total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
avg_discount = filtered_df["Discount"].mean()

col1, col2, col3 = st.columns(3)
col1.metric("Total Sales", f"${total_sales:,.0f}")
col2.metric("Total Profit", f"${total_profit:,.0f}")
col3.metric("Avg Discount", f"{avg_discount:.2%}")

st.markdown("---")

# -----------------------------
# Interactive Charts
# -----------------------------

# -----------------------------
# Interactive Charts (Reordered)
# -----------------------------

# 1. Sales Over Time
fig1 = px.line(
    filtered_df.groupby("Order Date")["Sales"].sum().reset_index(),
    x="Order Date",
    y="Sales",
    title="Sales Over Time"
)
st.plotly_chart(fig1, use_container_width=True)

# 2. Sales by Region
fig2 = px.bar(
    filtered_df.groupby("Region")["Sales"].sum().reset_index(),
    x="Region",
    y="Sales",
    title="Sales by Region",
    color="Region"
)
st.plotly_chart(fig2, use_container_width=True)

# 3. Sales by Category
fig3 = px.bar(
    filtered_df.groupby("Category")["Sales"].sum().reset_index(),
    x="Category",
    y="Sales",
    title="Sales by Category",
    color="Category"
)
st.plotly_chart(fig3, use_container_width=True)

# 4. Profit by Sub-Category
fig4 = px.bar(
    filtered_df.groupby("Sub-Category")["Profit"].sum().reset_index(),
    x="Sub-Category",
    y="Profit",
    title="Profit by Sub-Category",
    color="Profit"
)
st.plotly_chart(fig4, use_container_width=True)

# -----------------------------
# Optional: Export Filtered Data
# -----------------------------
st.subheader("Download Filtered Data")

csv = filtered_df.to_csv(index=False).encode("utf-8")
st.download_button(
    label="Download CSV",
    data=csv,
    file_name="filtered_superstore.csv",
    mime="text/csv"
)