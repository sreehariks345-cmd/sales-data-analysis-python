import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv("sales_data.csv")

# Show first rows
print(data.head())

# Total sales
total_sales = data["Sales_Amount"].sum()
print("Total Sales:", total_sales)

# Sales by region
sales_region = data.groupby("Region")["Sales_Amount"].sum()
print(sales_region)

# Plot graph
sales_region.plot(kind="bar")

plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")

plt.show()