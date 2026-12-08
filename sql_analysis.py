import sqlite3
import pandas as pd

# Connect to database
connection = sqlite3.connect("sv_machinery.db")

# ==============================
# 1. TOTAL REVENUE
# ==============================

query = """
SELECT SUM(Revenue) AS Total_Revenue
FROM sales;
"""

result = pd.read_sql_query(query, connection)

print("\n==============================")
print("TOTAL REVENUE")
print("==============================")
print(result)


# ==============================
# 2. TOTAL PROFIT
# ==============================

query = """
SELECT SUM(Profit) AS Total_Profit
FROM sales;
"""

result = pd.read_sql_query(query, connection)

print("\n==============================")
print("TOTAL PROFIT")
print("==============================")
print(result)


# ==============================
# 3. TOP PRODUCTS
# ==============================

query = """
SELECT
    p.Product_Name,
    p.Category,
    SUM(s.Revenue) AS Total_Revenue
FROM sales s
JOIN products p
    ON s.Product_ID = p.Product_ID
GROUP BY p.Product_Name, p.Category
ORDER BY Total_Revenue DESC
LIMIT 10;
"""

result = pd.read_sql_query(query, connection)

print("\n==============================")
print("TOP 10 PRODUCTS")
print("==============================")
print(result)


# ==============================
# 4. TOP CUSTOMERS
# ==============================

query = """
SELECT
    c.Customer_Name,
    c.City,
    c.Province,
    SUM(s.Revenue) AS Total_Revenue
FROM sales s
JOIN customers c
    ON s.Customer_ID = c.Customer_ID
GROUP BY c.Customer_Name, c.City, c.Province
ORDER BY Total_Revenue DESC
LIMIT 10;
"""

result = pd.read_sql_query(query, connection)

print("\n==============================")
print("TOP 10 CUSTOMERS")
print("==============================")
print(result)


# ==============================
# 5. REVENUE BY PROVINCE
# ==============================

query = """
SELECT
    c.Province,
    SUM(s.Revenue) AS Total_Revenue
FROM sales s
JOIN customers c
    ON s.Customer_ID = c.Customer_ID
GROUP BY c.Province
ORDER BY Total_Revenue DESC;
"""

result = pd.read_sql_query(query, connection)

print("\n==============================")
print("REVENUE BY PROVINCE")
print("==============================")
print(result)


# Close database
connection.close()

print("\n==============================")
print("SQL ANALYSIS COMPLETED!")
print("==============================")