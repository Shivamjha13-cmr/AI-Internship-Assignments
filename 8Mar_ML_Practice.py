# ML Concepts Practice

import pandas as pd

# Step 1: Create dataset
data = {
    "Study_Hours": [2, 4, 6, 8, 10],
    "Marks": [50, 60, 70, 85, 95]
}

df = pd.DataFrame(data)

print("Dataset:\n", df)

# Step 2: Feature & Label
X = df["Study_Hours"]
y = df["Marks"]

print("\nFeatures (X):", X.tolist())
print("Labels (y):", y.tolist())

# Step 3: Relationship
print("\nObservation: As study hours increase, marks also increase.")

# Step 4: Simple rule-based prediction
def predict(hours):
    if hours < 5:
        return "Low Marks"
    elif hours < 8:
        return "Average Marks"
    else:
        return "High Marks"

# Test predictions
print("\nPredictions:")
for h in [3, 6, 9]:
    print(f"Study Hours: {h} → {predict(h)}")
    