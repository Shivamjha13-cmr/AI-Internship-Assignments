# ML & Python Practice (Advanced)

import pandas as pd
import numpy as np

# Step 1: Create sample dataset
data = {
    "Numbers": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
}

df = pd.DataFrame(data)

print("Dataset:\n", df)

# Step 2: Apply operations
df["Square"] = df["Numbers"] ** 2
df["Cube"] = df["Numbers"] ** 3

print("\nAfter adding Square and Cube columns:\n", df)

# Step 3: Condition (Even/Odd)
df["Type"] = df["Numbers"].apply(lambda x: "Even" if x % 2 == 0 else "Odd")

print("\nAfter classifying Even/Odd:\n", df)

# Step 4: Function example
def factorial(n):
    fact = 1
    for i in range(1, n+1):
        fact *= i
    return fact

df["Factorial"] = df["Numbers"].apply(factorial)

print("\nAfter calculating Factorial:\n", df)

# Step 5: Basic statistics (ML concept)
print("\nStatistics:")
print("Mean:", np.mean(df["Numbers"]))
print("Median:", np.median(df["Numbers"]))
print("Standard Deviation:", np.std(df["Numbers"]))

# Step 6: Simple prediction logic (ML thinking)
# If number > 5 → High, else Low
df["Category"] = df["Numbers"].apply(lambda x: "High" if x > 5 else "Low")

print("\nFinal Dataset with Categories:\n", df)