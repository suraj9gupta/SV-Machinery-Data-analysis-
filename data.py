import pandas as pd
import random
from datetime import datetime, timedelta

# -----------------------------
# 1. BASIC DATA
# -----------------------------

random.seed(42)

# Customers
customer_names = [
    "Himalayan Foods Pvt Ltd",
    "Nepal Beverage Industries",
    "Sunrise Pharma",
    "Everest Packaging",
    "ABC Water Solutions",
    "Birat Manufacturing",
    "Koshi Chemical Industries",
    "Himalayan Dairy",
    "Nepal Paper Products",
    "Eastern Textile Mills",
    "Kathmandu Foods",
    "Pokhara Industries",
    "Janakpur Manufacturing",
    "Birgunj Steel",
    "Lalitpur Chemicals"
]

cities = [
    ("Biratnagar", "Koshi"),
    ("Kathmandu", "Bagmati"),
    ("Pokhara", "Gandaki"),
    ("Birgunj", "Madhesh"),
    ("Butwal", "Lumbini"),
    ("Dharan", "Koshi"),
    ("Chitwan", "Bagmati"),
    ("Janakpur", "Madhesh")
]

customer_types = [
    "Factory",
    "Industry",
    "Small Business",
    "Government"
]

# -----------------------------
# 2. PRODUCTS
# -----------------------------

products = [
    ["P001", "Automatic Filling Machine", "Machinery"],
    ["P002", "Automatic Capping Machine", "Machinery"],
    ["P003", "Sleeve Shrinking Tunnel Machine", "Machinery"],
    ["P004", "Boiler System", "Machinery"],
    ["P005", "Cooling Tower System", "Machinery"],
    ["P006", "D/M Plant", "Machinery"],
    ["P007", "R/O Plant", "Machinery"],
    ["P008", "Softener Plant", "Machinery"],
    ["P009", "Condenser System", "Machinery"],
    ["P010", "Dozing Chemicals", "Chemicals"],
    ["P011", "Descaling Chemicals", "Chemicals"],
    ["P012", "Industrial Process Chemicals", "Chemicals"]
]

products_df = pd.DataFrame(
    products,
    columns=["Product_ID", "Product_Name", "Category"]
)

# -----------------------------
# 3. CREATE CUSTOMERS
# -----------------------------

customers = []

for i in range(100):

    city, province = random.choice(cities)

    customers.append([
        f"C{i+1:03d}",
        random.choice(customer_names) + f" {i+1}",
        random.choice(customer_types),
        city,
        province
    ])

customers_df = pd.DataFrame(
    customers,
    columns=[
        "Customer_ID",
        "Customer_Name",
        "Customer_Type",
        "City",
        "Province"
    ]
)

# -----------------------------
# 4. EMPLOYEES
# -----------------------------

employees = [
    ["E001", "Technician 1", "Technician"],
    ["E002", "Technician 2", "Technician"],
    ["E003", "Sales Executive", "Sales"],
    ["E004", "Service Executive", "Service"],
    ["E005", "Operations Assistant", "Operations"]
]

employees_df = pd.DataFrame(
    employees,
    columns=["Employee_ID", "Employee_Name", "Role"]
)

# -----------------------------
# 5. GENERATE SALES
# -----------------------------

sales = []

start_date = datetime(2025, 1, 1)

for i in range(2000):

    sale_date = start_date + timedelta(
        days=random.randint(0, 600)
    )

    product = random.choice(products)

    customer_id = random.choice(
        customers_df["Customer_ID"].tolist()
    )

    quantity = random.randint(1, 20)

    # Machinery is expensive, chemicals are cheaper
    if product[2] == "Machinery":
        unit_price = random.randint(100000, 900000)
        unit_cost = int(unit_price * random.uniform(0.65, 0.85))
    else:
        unit_price = random.randint(1000, 10000)
        unit_cost = int(unit_price * random.uniform(0.50, 0.75))

    discount = random.randint(0, int(unit_price * 0.05))

    revenue = (quantity * unit_price) - discount

    cost = quantity * unit_cost

    profit = revenue - cost

    payment_status = random.choice([
        "Paid",
        "Paid",
        "Paid",
        "Pending",
        "Partial"
    ])

    sales.append([
        f"S{i+1:04d}",
        sale_date.strftime("%Y-%m-%d"),
        customer_id,
        product[0],
        quantity,
        unit_price,
        unit_cost,
        discount,
        revenue,
        cost,
        profit,
        payment_status
    ])

sales_df = pd.DataFrame(
    sales,
    columns=[
        "Sale_ID",
        "Sale_Date",
        "Customer_ID",
        "Product_ID",
        "Quantity",
        "Unit_Price",
        "Unit_Cost",
        "Discount",
        "Revenue",
        "Cost",
        "Profit",
        "Payment_Status"
    ]
)

# -----------------------------
# 6. GENERATE SERVICES
# -----------------------------

service_types = [
    "Installation",
    "Maintenance",
    "Repair",
    "Boiler Service",
    "Cooling Tower Service",
    "R/O Plant Service",
    "D/M Plant Service",
    "Softener Service",
    "Condenser Service",
    "Chemical Consultancy"
]

services = []

for i in range(1000):

    service_date = start_date + timedelta(
        days=random.randint(0, 600)
    )

    service_type = random.choice(service_types)

    status = random.choice([
        "Completed",
        "Completed",
        "Completed",
        "Pending",
        "In Progress"
    ])

    if status == "Completed":
        completion_days = random.randint(1, 10)
    else:
        completion_days = 0

    service_cost = random.randint(5000, 100000)

    services.append([
        f"SV{i+1:04d}",
        service_date.strftime("%Y-%m-%d"),
        random.choice(customers_df["Customer_ID"].tolist()),
        service_type,
        random.choice(products_df["Product_ID"].tolist()),
        random.choice(employees_df["Employee_ID"].tolist()),
        status,
        service_cost,
        completion_days
    ])

services_df = pd.DataFrame(
    services,
    columns=[
        "Service_ID",
        "Service_Date",
        "Customer_ID",
        "Service_Type",
        "Product_ID",
        "Employee_ID",
        "Status",
        "Service_Cost",
        "Completion_Days"
    ]
)

# -----------------------------
# 7. SAVE DATA
# -----------------------------

customers_df.to_csv("customers.csv", index=False)
products_df.to_csv("products.csv", index=False)
sales_df.to_csv("sales.csv", index=False)
services_df.to_csv("services.csv", index=False)
employees_df.to_csv("employees.csv", index=False)

# -----------------------------
# 8. SUCCESS MESSAGE
# -----------------------------

print("--------------------------------")
print("DATASET CREATED SUCCESSFULLY!")
print("--------------------------------")

print("Customers:", len(customers_df))
print("Products:", len(products_df))
print("Sales:", len(sales_df))
print("Services:", len(services_df))
print("Employees:", len(employees_df))

print("--------------------------------")