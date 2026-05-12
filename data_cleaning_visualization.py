import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Reading the dataset
data = pd.read_csv("sales_data.csv")

print("Original Data")
print(data)

# Removing duplicate rows
data = data.drop_duplicates()

# Filling missing values
data["Age"] = data["Age"].fillna(data["Age"].mean())
data["Sales"] = data["Sales"].fillna(data["Sales"].mean())

# Removing outliers from Sales column
Q1 = data["Sales"].quantile(0.25)
Q3 = data["Sales"].quantile(0.75)

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

data = data[(data["Sales"] >= lower) & (data["Sales"] <= upper)]

# Removing unrealistic age values
data = data[data["Age"] <= 100]

print("\nCleaned Data")
print(data)

# Saving cleaned dataset
data.to_csv("output_cleaned_data.csv", index=False)

# Creating folder for charts
os.makedirs("charts", exist_ok=True)

# Chart 1 - Sales by City
plt.figure(figsize=(7,5))

data.groupby("City")["Sales"].mean().plot(kind="bar")

plt.title("Average Sales by City")
plt.xlabel("City")
plt.ylabel("Sales")

plt.tight_layout()
plt.savefig("charts/sales_by_city.png")
plt.close()

# Chart 2 - Product Distribution
plt.figure(figsize=(6,6))

data["Product"].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%"
)

plt.title("Product Distribution")
plt.ylabel("")

plt.savefig("charts/product_distribution.png")
plt.close()

# Chart 3 - Age Distribution
plt.figure(figsize=(7,5))

sns.histplot(data["Age"], bins=6, kde=True)

plt.title("Customer Age Distribution")
plt.xlabel("Age")

plt.tight_layout()
plt.savefig("charts/age_distribution.png")
plt.close()

# Final Insights
print("\nInsights")

top_city = data.groupby("City")["Sales"].mean().idxmax()
print("Highest sales city:", top_city)

top_product = data["Product"].value_counts().idxmax()
print("Most sold product:", top_product)

avg_sales = data["Sales"].mean()
print("Average sales:", round(avg_sales, 2))

print("\nProject Completed")
