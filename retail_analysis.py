import pandas as pd

df = pd.read_csv("retail_sales.csv")

# Dataset information
print("Dataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nDataset Information:")
df.info()

print("\nStatistical Summary:")
print(df.describe())

# Convert order_date into datetime format
df["order_date"] = pd.to_datetime(df["order_date"])

# Calculate total sales
df["total_sales"] = df["quantity"] * df["unit_price"]

# Display updated dataset
print("\nUpdated Sales Dataset:")
print(df[["order_id", "order_date", "product", "quantity",
          "unit_price", "total_sales"]])

# Calculate total revenue
print("\nTotal Revenue:")
print(df["total_sales"].sum())

# Product-wise sales analysis
product_sales = df.groupby("product")["total_sales"].sum()

product_sales = product_sales.sort_values(ascending=False)

print("\nProduct-wise Revenue:")
print(product_sales)

# Category-wise sales analysis
category_sales = df.groupby("category")["total_sales"].sum()

category_sales = category_sales.sort_values(ascending=False)

print("\nCategory-wise Revenue:")
print(category_sales)

# Region-wise sales analysis
region_sales = df.groupby("region")["total_sales"].sum()

region_sales = region_sales.sort_values(ascending=False)

print("\nRegion-wise Revenue:")
print(region_sales)

# Monthly sales analysis
df["month"] = df["order_date"].dt.month_name()

monthly_sales = df.groupby("month")["total_sales"].sum()

print("\nMonthly Revenue:")
print(monthly_sales)

# Monthly revenue in chronological order
monthly_sales = (
    df.groupby(df["order_date"].dt.to_period("M"))["total_sales"]
    .sum()
    .sort_index()
)

print("\nMonthly Revenue (Chronological):")
print(monthly_sales)

import matplotlib.pyplot as plt

# Product-wise revenue chart
plt.figure(figsize=(10, 6))

plt.bar(product_sales.index, product_sales.values)

plt.title("Product-wise Revenue Analysis")
plt.xlabel("Product")
plt.ylabel("Revenue (₹)")
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

# Category-wise revenue pie chart
plt.figure(figsize=(7, 7))

plt.pie(
    category_sales.values,
    labels=category_sales.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Category-wise Revenue Distribution")
plt.show()

# Region-wise revenue bar chart
plt.figure(figsize=(8, 5))

plt.bar(region_sales.index, region_sales.values)

plt.title("Region-wise Revenue Analysis")
plt.xlabel("Region")
plt.ylabel("Revenue (₹)")

plt.tight_layout()
plt.show()

# Monthly revenue trend chart
plt.figure(figsize=(8, 5))

plt.plot(
    monthly_sales.index.astype(str),
    monthly_sales.values,
    marker="o"
)

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue (₹)")

plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Data Quality Checks
print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

print("\nDuplicate Order IDs:")
print(df["order_id"].duplicated().sum())