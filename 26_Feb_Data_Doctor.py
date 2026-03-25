# Data Cleaning - Data Doctor

import pandas as pd

# Sample dataset with missing values and duplicates
data = pd.DataFrame({
    "Name": ["Amit", "Rahul", "Sneha", "Amit", None],
    "Marks": [85, None, 92, 85, 75]
})

print("Original Data:\n", data)

# Remove duplicates
data = data.drop_duplicates()

# Fill missing values
data["Marks"] = data["Marks"].fillna(data["Marks"].mean())
data["Name"] = data["Name"].fillna("Unknown")

# Standardize text
data["Name"] = data["Name"].str.lower()

print("\nCleaned Data:\n", data)