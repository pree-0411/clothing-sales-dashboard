# Clothing Brand Sales Dashboard
# Save this file in the SAME folder as clothing_brand_sales.csv
# Run: streamlit run clothing_sales_dashboard.py

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

st.set_page_config(page_title="Clothing Brand Sales Dashboard", layout="wide")
st.title("Clothing Brand Sales Dashboard")
st.caption("Sales analysis using Python, Pandas, Matplotlib and Streamlit")

csv_path = Path(__file__).with_name("clothing_brand_sales.csv")
df = pd.read_csv(csv_path)

required_columns = ["Brand", "Product", "Category", "Price", "Quantity", "Rating"]
missing_columns = [col for col in required_columns if col not in df.columns]
if missing_columns:
    st.error(f"Missing required columns: {missing_columns}")
    st.stop()

for col in ["Price", "Quantity", "Rating"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")
df = df.dropna(subset=["Brand", "Price", "Quantity", "Rating"]).copy()
df["Revenue"] = df["Price"] * df["Quantity"]

st.header("1. Complete Dataset")
st.dataframe(df, use_container_width=True)
st.subheader("First 5 Rows")
st.dataframe(df.head(), use_container_width=True)

total_revenue = df["Revenue"].sum()
st.header("2. Total Sales Revenue")
st.metric("Total Sales Revenue", f"₹{total_revenue:,.2f}")

st.header("3. Highest Revenue Brand")
brand_revenue = df.groupby("Brand")["Revenue"].sum().sort_values(ascending=False)
top_brand = brand_revenue.idxmax()
top_revenue = brand_revenue.max()
st.metric("Top Brand", top_brand, f"Revenue: ₹{top_revenue:,.2f}")
st.dataframe(brand_revenue.rename("Total Revenue").reset_index(), use_container_width=True)

st.header("4. Average Analysis")
col1, col2 = st.columns(2)
col1.metric("Average Product Price", f"₹{df['Price'].mean():,.2f}")
col2.metric("Average Customer Rating", f"{df['Rating'].mean():.2f} / 5")

st.header("5. Category-wise Product Count")
category_counts = df["Category"].value_counts().rename_axis("Category").reset_index(name="Product Count")
st.dataframe(category_counts, use_container_width=True)

st.header("6. Products Above ₹2,000")
st.dataframe(df[df["Price"] > 2000], use_container_width=True)

st.header("7. Brand-wise Revenue Chart")
selected_brands = st.multiselect(
    "Select brands to display",
    options=brand_revenue.index.tolist(),
    default=brand_revenue.index.tolist()
)
chart_data = brand_revenue.loc[selected_brands]
fig, ax = plt.subplots(figsize=(9, 4.5))
ax.bar(chart_data.index, chart_data.values)
ax.set_title("Total Revenue by Clothing Brand")
ax.set_xlabel("Brand")
ax.set_ylabel("Revenue (₹)")
ax.tick_params(axis="x", rotation=25)
fig.tight_layout()
st.pyplot(fig)
plt.close(fig)

st.success("Dashboard generated successfully.")
