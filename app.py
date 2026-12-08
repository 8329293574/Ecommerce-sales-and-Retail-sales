import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(page_title="E-Commerce Sales Dashboard", layout="wide")
st.title("🛍️ E-Commerce Sales Analysis")
df = pd.read_csv(Path(__file__).parent / "data" / "sales_data.csv", parse_dates=["order_date"])
df["month"] = df["order_date"].dt.to_period("M").astype(str)

regions = ["All"] + sorted(df["region"].unique().tolist())
categories = ["All"] + sorted(df["category"].unique().tolist())
c1, c2 = st.columns(2)
region = c1.selectbox("Select region", regions)
category = c2.selectbox("Select category", categories)
filtered = df.copy()
if region != "All": filtered = filtered[filtered.region == region]
if category != "All": filtered = filtered[filtered.category == category]

a,b,c,d = st.columns(4)
a.metric("Total revenue", f"₹{filtered.revenue.sum():,.0f}")
b.metric("Total profit", f"₹{filtered.profit.sum():,.0f}")
c.metric("Orders", f"{filtered.order_id.nunique():,}")
d.metric("Average order value", f"₹{filtered.revenue.mean():,.0f}")

st.subheader("Monthly revenue")
monthly = filtered.groupby("month")["revenue"].sum()
st.line_chart(monthly)
left,right = st.columns(2)
with left:
    st.subheader("Revenue by product")
    st.bar_chart(filtered.groupby("product")["revenue"].sum().sort_values(ascending=False))
with right:
    st.subheader("Profit by region")
    st.bar_chart(filtered.groupby("region")["profit"].sum())
st.subheader("Filtered data")
st.dataframe(filtered, use_container_width=True)
st.download_button("Download filtered CSV", filtered.to_csv(index=False), "filtered_sales.csv", "text/csv")
