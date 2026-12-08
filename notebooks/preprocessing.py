
# ==========================================
# CUSTOMER CHURN PREDICTION SYSTEM
# PRACTICAL 2: DATA PREPROCESSING
# ==========================================

import pandas as pd
from pathlib import Path

# Find the main project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Load the dataset
dataset_path = BASE_DIR / "data" / "Telco-Customer-Churn.csv"

data = pd.read_csv(dataset_path)

print("\n========== ORIGINAL DATASET ==========")

# Display first five records
print(data.head())

# Display dataset shape
print("\nDataset Shape:", data.shape)

# Check missing values
print("\n========== MISSING VALUES ==========")
print(data.isnull().sum())

# Check duplicate records
print("\nDuplicate Records:", data.duplicated().sum())

# Remove duplicate records
data = data.drop_duplicates()

# Remove unnecessary customer ID
if "customerID" in data.columns:
    data = data.drop("customerID", axis=1)

# Convert TotalCharges into numeric format
data["TotalCharges"] = pd.to_numeric(
    data["TotalCharges"], errors="coerce"
)

# Check missing values after conversion
print("\nMissing Values After Conversion:")
print(data.isnull().sum())

# Remove rows with missing values
data = data.dropna()

# Check target column
print("\n========== CHURN DISTRIBUTION ==========")
print(data["Churn"].value_counts())

# Calculate churn percentage
churn_percentage = (
    data["Churn"].value_counts(normalize=True) * 100
)

print("\nChurn Percentage:")
print(churn_percentage)

# Save cleaned dataset
output_path = BASE_DIR / "data" / "cleaned_customer_churn.csv"

data.to_csv(output_path, index=False)

print("\n========== PREPROCESSING COMPLETED ==========")
print("Cleaned dataset saved successfully!")
print("Final Dataset Shape:", data.shape)
print("Saved Location:", output_path)
