import pandas as pd

# ==============================
# 1. LOAD DATA
# ==============================

sales = pd.read_csv("Data/sales.csv")

print("Original data:")
print(sales.head())


# ==============================
# 2. CHECK DATA
# ==============================

print("\nNumber of rows and columns:")
print(sales.shape)

print("\nColumn names:")
print(sales.columns.tolist())

print("\nMissing values:")
print(sales.isnull().sum())

print("\nDuplicate rows:")
print(sales.duplicated().sum())


# ==============================
# 3. CONVERT DATE
# ==============================

sales["Sale_Date"] = pd.to_datetime(sales["Sale_Date"])


# ==============================
# 4. REMOVE DUPLICATES
# ==============================

sales = sales.drop_duplicates()


# ==============================
# 5. CHECK INVALID VALUES
# ==============================

print("\nNegative quantities:")
print((sales["Quantity"] < 0).sum())

print("\nNegative revenue:")
print((sales["Revenue"] < 0).sum())

print("\nNegative profit:")
print((sales["Profit"] < 0).sum())


# ==============================
# 6. SAVE CLEAN DATA
# ==============================

sales.to_csv("Data/clean_sales.csv", index=False)

print("\n==============================")
print("DATA CLEANING COMPLETED!")
print("==============================")

print("Clean rows:", len(sales))

# ==============================
# 7. BUSINESS ANALYSIS
# ==============================

print("\n==============================")
print("BUSINESS ANALYSIS")
print("==============================")


# Total Revenue
total_revenue = sales["Revenue"].sum()

print("\nTotal Revenue:")
print(total_revenue)


# Total Cost
total_cost = sales["Cost"].sum()

print("\nTotal Cost:")
print(total_cost)


# Total Profit
total_profit = sales["Profit"].sum()

print("\nTotal Profit:")
print(total_profit)


# Total Orders
total_orders = sales["Sale_ID"].nunique()

print("\nTotal Orders:")
print(total_orders)


# Total Quantity Sold
total_quantity = sales["Quantity"].sum()

print("\nTotal Quantity Sold:")
print(total_quantity)


# Average Order Value
average_order_value = sales["Revenue"].mean()

print("\nAverage Order Value:")
print(average_order_value)

# ==============================
# 8. PRODUCT ANALYSIS
# ==============================

# Revenue by Product
product_revenue = (
    sales.groupby("Product_ID")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

print("\n==============================")
print("REVENUE BY PRODUCT")
print("==============================")

print(product_revenue)


# Quantity sold by Product
product_quantity = (
    sales.groupby("Product_ID")["Quantity"]
    .sum()
    .sort_values(ascending=False)
)

print("\n==============================")
print("QUANTITY SOLD BY PRODUCT")
print("==============================")

print(product_quantity)

# ==============================
# 9. PRODUCT NAME ANALYSIS
# ==============================

# Load product data
products = pd.read_csv("Data/products.csv")

# Combine sales with product information
sales_with_products = sales.merge(
    products,
    on="Product_ID",
    how="left"
)

# Revenue by product name
product_name_revenue = (
    sales_with_products
    .groupby(["Product_Name", "Category"])["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

print("\n==============================")
print("REVENUE BY PRODUCT NAME")
print("==============================")

print(product_name_revenue)


# Quantity by product name
product_name_quantity = (
    sales_with_products
    .groupby(["Product_Name", "Category"])["Quantity"]
    .sum()
    .sort_values(ascending=False)
)

print("\n==============================")
print("QUANTITY BY PRODUCT NAME")
print("==============================")

print(product_name_quantity)

# ==============================
# 10. CUSTOMER ANALYSIS
# ==============================

# Load customer data
customers = pd.read_csv("Data/customers.csv")

# Combine sales with customer information
sales_with_customers = sales.merge(
    customers,
    on="Customer_ID",
    how="left"
)

# Revenue by customer
customer_revenue = (
    sales_with_customers
    .groupby(
        ["Customer_Name", "Customer_Type", "City", "Province"]
    )["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

print("\n==============================")
print("TOP CUSTOMERS BY REVENUE")
print("==============================")

print(customer_revenue.head(10))


# Quantity purchased by customer
customer_quantity = (
    sales_with_customers
    .groupby("Customer_Name")["Quantity"]
    .sum()
    .sort_values(ascending=False)
)

print("\n==============================")
print("TOP CUSTOMERS BY QUANTITY")
print("==============================")

print(customer_quantity.head(10))

# ==============================
# 11. PROVINCE ANALYSIS
# ==============================

province_revenue = (
    sales_with_customers
    .groupby("Province")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

print("\n==============================")
print("REVENUE BY PROVINCE")
print("==============================")

print(province_revenue)


# Quantity sold by province

province_quantity = (
    sales_with_customers
    .groupby("Province")["Quantity"]
    .sum()
    .sort_values(ascending=False)
)

print("\n==============================")
print("QUANTITY BY PROVINCE")
print("==============================")

print(province_quantity)

# ==============================
# 12. MONTHLY SALES ANALYSIS
# ==============================

sales["Month"] = sales["Sale_Date"].dt.to_period("M")

monthly_revenue = (
    sales.groupby("Month")["Revenue"]
    .sum()
    .sort_index()
)

print("\n==============================")
print("MONTHLY REVENUE")
print("==============================")

print(monthly_revenue)

# ==============================
# 13. MONTHLY REVENUE GRAPH
# ==============================

import matplotlib.pyplot as plt

plt.figure(figsize=(12, 6))

plt.plot(
    monthly_revenue.index.astype(str),
    monthly_revenue.values,
    marker="o"
)

plt.title("Monthly Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue (NPR)")

plt.xticks(rotation=45)

plt.tight_layout()

plt.show()

# ==============================
# 14. PRODUCT REVENUE GRAPH
# ==============================

top_products = (
    sales_with_products
    .groupby("Product_Name")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(12, 7))

top_products.plot(kind="bar")

plt.title("Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Revenue (NPR)")

plt.xticks(rotation=45, ha="right")

plt.tight_layout()

plt.show()

# ==============================
# 15. PROVINCE REVENUE GRAPH
# ==============================

province_revenue = (
    sales_with_customers
    .groupby("Province")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(10, 6))

province_revenue.plot(kind="bar")

plt.title("Revenue by Province")
plt.xlabel("Province")
plt.ylabel("Revenue (NPR)")

plt.xticks(rotation=45)

plt.tight_layout()

plt.show()

# ==============================
# 16. TOP CUSTOMER REVENUE GRAPH
# ==============================

top_customers = (
    sales_with_customers
    .groupby("Customer_Name")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(12, 6))

top_customers.plot(kind="bar")

plt.title("Top 10 Customers by Revenue")
plt.xlabel("Customer")
plt.ylabel("Revenue (NPR)")

plt.xticks(rotation=45, ha="right")

plt.tight_layout()

plt.show()

# ==============================
# 17. PROFIT ANALYSIS
# ==============================

# Total profit by product
product_profit = (
    sales_with_products
    .groupby("Product_Name")["Profit"]
    .sum()
    .sort_values(ascending=False)
)

print("\n==============================")
print("PROFIT BY PRODUCT")
print("==============================")

print(product_profit)


# ==============================
# 18. PROFIT GRAPH
# ==============================

top_profit_products = product_profit.head(10)

plt.figure(figsize=(12, 6))

top_profit_products.plot(kind="bar")

plt.title("Top 10 Products by Profit")
plt.xlabel("Product")
plt.ylabel("Profit (NPR)")

plt.xticks(rotation=45, ha="right")

plt.tight_layout()

plt.show()

# ==============================
# 19. PROFIT MARGIN ANALYSIS
# ==============================

total_profit_margin = (
    sales["Profit"].sum() / sales["Revenue"].sum()
) * 100

print("\n==============================")
print("OVERALL PROFIT MARGIN")
print("==============================")

print(f"{total_profit_margin:.2f}%")

# ==============================
# 20. PROFIT MARGIN BY PRODUCT
# ==============================

product_profit_margin = (
    sales_with_products
    .groupby("Product_Name")
    .agg({
        "Revenue": "sum",
        "Profit": "sum"
    })
)

product_profit_margin["Profit_Margin"] = (
    product_profit_margin["Profit"]
    / product_profit_margin["Revenue"]
) * 100

product_profit_margin = (
    product_profit_margin
    .sort_values("Profit_Margin", ascending=False)
)

print("\n==============================")
print("PROFIT MARGIN BY PRODUCT")
print("==============================")

print(product_profit_margin)

# ==============================
# 21. CATEGORY ANALYSIS
# ==============================

category_analysis = (
    sales_with_products
    .groupby("Category")
    .agg({
        "Revenue": "sum",
        "Cost": "sum",
        "Profit": "sum",
        "Quantity": "sum"
    })
)

category_analysis["Profit_Margin"] = (
    category_analysis["Profit"]
    / category_analysis["Revenue"]
) * 100

print("\n==============================")
print("CATEGORY ANALYSIS")
print("==============================")

print(category_analysis)

# ==============================
# 22. CATEGORY REVENUE GRAPH
# ==============================

category_analysis["Revenue"].plot(
    kind="bar",
    figsize=(8, 5)
)

plt.title("Revenue by Category")
plt.xlabel("Category")
plt.ylabel("Revenue (NPR)")

plt.xticks(rotation=0)

plt.tight_layout()

plt.show()


# ==============================
# 23. SERVICE ANALYSIS
# ==============================

services = pd.read_csv("Data/services.csv")

print("\n==============================")
print("SERVICE COLUMNS")
print("==============================")

print(services.columns.tolist())

print("\n==============================")
print("SERVICE DATA")
print("==============================")

print(services.head(10))

# ==============================
# 24. SERVICE TYPE ANALYSIS
# ==============================

service_analysis = (
    services
    .groupby("Service_Type")
    .agg(
        Total_Services=("Service_ID", "count"),
        Total_Service_Cost=("Service_Cost", "sum"),
        Average_Service_Cost=("Service_Cost", "mean")
    )
    .sort_values("Total_Services", ascending=False)
)

print("\n==============================")
print("SERVICE TYPE ANALYSIS")
print("==============================")

print(service_analysis)

# ==============================
# 25. SERVICE TYPE GRAPH
# ==============================

service_analysis["Total_Services"].plot(
    kind="bar",
    figsize=(12, 6)
)

plt.title("Number of Services by Service Type")
plt.xlabel("Service Type")
plt.ylabel("Number of Services")

plt.xticks(rotation=45, ha="right")

plt.tight_layout()

plt.show()

# ==============================
# 26. SERVICE STATUS ANALYSIS
# ==============================

status_count = services["Status"].value_counts()

print("\n==============================")
print("SERVICE STATUS")
print("==============================")

print(status_count)

# ==============================
# 27. COMPLETION TIME ANALYSIS
# ==============================

completed_services = services[
    services["Status"] == "Completed"
]

average_completion_time = completed_services[
    "Completion_Days"
].mean()

print("\n==============================")
print("COMPLETION TIME ANALYSIS")
print("==============================")

print(
    f"Average completion time: "
    f"{average_completion_time:.2f} days"
)

# ==============================
# 28. COMPLETION TIME BY SERVICE
# ==============================

completion_by_service = (
    completed_services
    .groupby("Service_Type")["Completion_Days"]
    .agg(["mean", "min", "max"])
    .sort_values("mean", ascending=False)
)

print("\n==============================")
print("COMPLETION TIME BY SERVICE")
print("==============================")

print(completion_by_service)

# ==============================
# 29. COMPLETION TIME GRAPH
# ==============================

completion_by_service["mean"].plot(
    kind="bar",
    figsize=(12, 6)
)

plt.title("Average Completion Time by Service Type")
plt.xlabel("Service Type")
plt.ylabel("Average Completion Days")

plt.xticks(rotation=45, ha="right")

plt.tight_layout()

plt.show()

# ==============================
# 28. COMPLETION TIME BY SERVICE
# ==============================

completion_by_service = (
    completed_services
    .groupby("Service_Type")["Completion_Days"]
    .agg(["mean", "min", "max"])
    .sort_values("mean", ascending=False)
)

print("\n==============================")
print("COMPLETION TIME BY SERVICE")
print("==============================")

print(completion_by_service)

# ==============================
# 29. COMPLETION TIME GRAPH
# ==============================

completion_by_service["mean"].plot(
    kind="bar",
    figsize=(12, 6)
)

plt.title("Average Completion Time by Service Type")
plt.xlabel("Service Type")
plt.ylabel("Average Completion Days")

plt.xticks(rotation=45, ha="right")

plt.tight_layout()

plt.show()
