
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

print("Libraries imported successfully!")


# Load customer churn dataset

data = pd.read_csv(
    "data/Telco-Customer-Churn.csv"
)

# Display first five records

print(data.head())


# Display number of rows and columns

print("Dataset Shape:")
print(data.shape)

# Display all column names

print("Column Names:")
print(data.columns)

# Display dataset information

print("Dataset Information:")
data.info()

# Check missing values

print("Missing Values:")
print(data.isnull().sum())

# Check duplicate records

print("Duplicate Records:")
print(data.duplicated().sum())


# Count customers who stayed and left

print(data["Churn"].value_counts())

# Calculate percentage

print(data["Churn"].value_counts(normalize=True) * 100)

# Create graph

sns.countplot(data=data, x="Churn")

plt.title("Customer Churn Distribution")
plt.xlabel("Customer Churn")
plt.ylabel("Number of Customers")

plt.savefig("churn_distribution.png")

plt.show()


plt.figure(figsize=(8, 5))

sns.histplot(
    data=data,
    x="tenure",
    hue="Churn",
    bins=30,
    multiple="stack"
)

plt.title("Customer Tenure vs Churn")
plt.xlabel("Tenure in Months")
plt.ylabel("Number of Customers")

plt.savefig("tenure_analysis.png")

plt.show()


plt.figure(figsize=(8, 5))

sns.boxplot(
    data=data,
    x="Churn",
    y="MonthlyCharges"
)

plt.title("Monthly Charges vs Customer Churn")
plt.xlabel("Customer Churn")
plt.ylabel("Monthly Charges")

plt.savefig("monthly_charges.png")

plt.show()


# Convert TotalCharges to numeric

data["TotalCharges"] = pd.to_numeric(
    data["TotalCharges"],
    errors="coerce"
)

# Select numerical columns

numeric_data = data.select_dtypes(
    include=["number"]
)

# Create correlation heatmap

plt.figure(figsize=(12, 8))

sns.heatmap(
    numeric_data.corr(),
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Customer Churn Dataset Correlation")

plt.savefig("correlation_heatmap.png")

plt.show()
