import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "sales_data.csv"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

df = pd.read_csv(DATA, parse_dates=["order_date"])
df["month"] = df["order_date"].dt.to_period("M").astype(str)

print("\n===== E-COMMERCE SALES ANALYSIS =====")
print(f"Orders: {df['order_id'].nunique():,}")
print(f"Revenue: ₹{df['revenue'].sum():,.2f}")
print(f"Profit: ₹{df['profit'].sum():,.2f}")
print(f"Average order value: ₹{df['revenue'].mean():,.2f}")

print("\nTop products by revenue:")
print(df.groupby("product")["revenue"].sum().sort_values(ascending=False).head(10).round(2))
print("\nCategory performance:")
print(df.groupby("category")[["revenue", "profit"]].sum().sort_values("revenue", ascending=False).round(2))
print("\nRegion performance:")
print(df.groupby("region")[["revenue", "profit"]].sum().sort_values("revenue", ascending=False).round(2))

monthly = df.groupby("month", as_index=False)[["revenue", "profit"]].sum()
monthly.to_csv(OUT / "monthly_summary.csv", index=False)
df.groupby("category", as_index=False)[["revenue", "profit"]].sum().to_csv(OUT / "category_summary.csv", index=False)

fig, axes = plt.subplots(2, 2, figsize=(14, 9))
monthly.plot(x="month", y="revenue", ax=axes[0,0], legend=False, title="Monthly Revenue")
axes[0,0].tick_params(axis="x", rotation=70)
df.groupby("category")["revenue"].sum().sort_values().plot(kind="barh", ax=axes[0,1], title="Revenue by Category")
df.groupby("region")["profit"].sum().sort_values().plot(kind="bar", ax=axes[1,0], title="Profit by Region")
df.groupby("product")["quantity"].sum().sort_values(ascending=False).head(8).plot(kind="bar", ax=axes[1,1], title="Top Products by Quantity")
axes[1,1].tick_params(axis="x", rotation=35)
plt.tight_layout()
plt.savefig(OUT / "sales_dashboard.png", dpi=160)
print(f"\nSaved reports and chart in: {OUT}")
