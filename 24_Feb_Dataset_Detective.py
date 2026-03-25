# Dataset Detective

import pandas as pd


data = pd.read_csv("dataset.csv")

print("Top Rows:")
print(data.head())

print("\nHighest values in columns:")
print(data.max(numeric_only=True))

print("\nMissing values:")
print(data.isnull().sum())