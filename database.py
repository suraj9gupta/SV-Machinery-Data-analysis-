import pandas as pd
import sqlite3

# ==============================
# LOAD DATA
# ==============================

customers = pd.read_csv("Data/customers.csv")
products = pd.read_csv("Data/products.csv")
sales = pd.read_csv("Data/clean_sales.csv")
services = pd.read_csv("Data/services.csv")
employees = pd.read_csv("Data/employees.csv")


# ==============================
# CREATE DATABASE
# ==============================

connection = sqlite3.connect("sv_machinery.db")


# ==============================
# CREATE TABLES
# ==============================

customers.to_sql(
    "customers",
    connection,
    if_exists="replace",
    index=False
)

products.to_sql(
    "products",
    connection,
    if_exists="replace",
    index=False
)

sales.to_sql(
    "sales",
    connection,
    if_exists="replace",
    index=False
)

services.to_sql(
    "services",
    connection,
    if_exists="replace",
    index=False
)

employees.to_sql(
    "employees",
    connection,
    if_exists="replace",
    index=False
)


print("================================")
print("DATABASE CREATED SUCCESSFULLY")
print("================================")

print("Customers:", len(customers))
print("Products:", len(products))
print("Sales:", len(sales))
print("Services:", len(services))
print("Employees:", len(employees))


connection.close()