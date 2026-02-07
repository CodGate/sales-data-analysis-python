import pandas as pd
import matplotlib.pyplot as plt
import os

os.makedirs("charts", exist_ok=True)

df = pd.read_csv("data.csv")
df["Date"] = pd.to_datetime(df["Date"])
df["Revenue"] = df["Quantity"] * df["Price"]

df["Month"] = df["Date"].dt.to_period("M")
monthly = df.groupby("Month")["Revenue"].sum()

plt.figure(figsize=(10,5))
monthly.plot(marker="o")
plt.title("Monthly Revenue Trend")
plt.savefig("charts/monthly_sales.png")
plt.close()

product = df.groupby("Product")["Revenue"].sum()
plt.figure(figsize=(8,5))
plt.bar(product.index, product.values)
plt.title("Product-wise Revenue")
plt.savefig("charts/product_wise_sales.png")
plt.close()

plt.figure(figsize=(10,5))
plt.plot(df["Date"], df["Revenue"], marker="o")
plt.title("Revenue Trend Over Time")
plt.savefig("charts/revenue_trend.png")
plt.close()

top = df.groupby("Product")["Quantity"].sum().sort_values(ascending=False)
plt.figure(figsize=(8,5))
plt.bar(top.index, top.values)
plt.title("Top Selling Products")
plt.savefig("charts/top_products.png")
plt.close()
