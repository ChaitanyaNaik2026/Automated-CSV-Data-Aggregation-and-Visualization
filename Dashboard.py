# Dashboard.py

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import glob
import os
import io

# Set Streamlit page config
st.set_page_config(page_title="CSV Sales Dashboard", layout="wide")
sns.set(style="whitegrid")

# Main title
st.title("📊 Sales Dashboard - CSV Aggregator")
st.markdown("Analyze sales performance by region, product, and date using uploaded CSV data stored in the `Data` folder.")

# Step 1: Load all CSV files from 'Data' directory
csv_files = glob.glob(os.path.join("Data", "*.csv"))

if not csv_files:
    st.warning("⚠️ No CSV files found in the 'Data' folder. Please add a file like 'sales.csv'.")
    st.stop()

# Combine all CSVs
dataframes = []
for file in csv_files:
    try:
        df = pd.read_csv(file)
        dataframes.append(df)
    except Exception as e:
        st.error(f"Error loading {file}: {e}")

df = pd.concat(dataframes, ignore_index=True)

# Step 2: Data Cleaning
df.columns = [col.strip().lower() for col in df.columns]
df.dropna(subset=['date', 'product', 'region', 'revenue'], inplace=True)

# Convert date & revenue to correct types
df['date'] = pd.to_datetime(df['date'], errors='coerce')
df['revenue'] = pd.to_numeric(df['revenue'], errors='coerce')
df.dropna(subset=['date', 'revenue'], inplace=True)

# Sidebar filters
st.sidebar.header("🔍 Filters")
available_regions = ['All'] + sorted(df['region'].dropna().unique().tolist())
available_products = ['All'] + sorted(df['product'].dropna().unique().tolist())

selected_region = st.sidebar.selectbox("Select Region", available_regions)
selected_product = st.sidebar.selectbox("Select Product", available_products)
start_date = st.sidebar.date_input("Start Date", df['date'].min().date())
end_date = st.sidebar.date_input("End Date", df['date'].max().date())

# Apply filters
filtered_df = df.copy()

if selected_region != "All":
    filtered_df = filtered_df[filtered_df['region'] == selected_region]

if selected_product != "All":
    filtered_df = filtered_df[filtered_df['product'] == selected_product]

filtered_df = filtered_df[
    (filtered_df['date'].dt.date >= start_date) &
    (filtered_df['date'].dt.date <= end_date)
]

# Step 3: KPIs
total_revenue = filtered_df['revenue'].sum()
total_orders = len(filtered_df)

col1, col2 = st.columns(2)
col1.metric("💰 Total Revenue", f"₹{total_revenue:,.0f}")
col2.metric("📦 Total Sales Records", total_orders)

# Step 4: Revenue Over Time
st.subheader("📈 Revenue Trend")

revenue_by_date = (
    filtered_df.groupby('date')['revenue']
    .sum()
    .sort_index()
)

fig, ax = plt.subplots(figsize=(10, 4))
revenue_by_date.plot(kind='line', marker='o', ax=ax, color='green')
ax.set_title("Revenue Over Time")
ax.set_ylabel("Revenue")
ax.set_xlabel("Date")
st.pyplot(fig)

# Download plot
buf = io.BytesIO()
fig.savefig(buf, format="png")
st.download_button(
    label="📥 Download Revenue Trend Plot",
    data=buf.getvalue(),
    file_name="revenue_trend.png",
    mime="image/png"
)

# Step 5: Top Performing Products
st.subheader("🏆 Top Selling Products")

top_products = (
    filtered_df.groupby('product')['revenue']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

fig2, ax2 = plt.subplots(figsize=(8, 5))
sns.barplot(x=top_products.values, y=top_products.index, palette='Blues_d', ax=ax2)
ax2.set_title("Top 10 Products by Revenue")
ax2.set_xlabel("Revenue")
st.pyplot(fig2)

# Download plot
buf2 = io.BytesIO()
fig2.savefig(buf2, format="png")
st.download_button(
    label="📥 Download Top Products Plot",
    data=buf2.getvalue(),
    file_name="top_products.png",
    mime="image/png"
)

# Step 6: Optional - Show Raw Data
with st.expander("📄 Show Raw Data"):
    st.dataframe(filtered_df)

    # Download filtered data as CSV
    csv_buf = filtered_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="📄 Download Filtered Data (CSV)",
        data=csv_buf,
        file_name="filtered_data.csv",
        mime="text/csv"
    )

