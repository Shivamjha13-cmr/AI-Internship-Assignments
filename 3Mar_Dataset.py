# Build Your First Dataset (Study Hours vs Marks)

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# Step 1: Create dataset
data = {
    "Study_Hours": [2, 3, 4, 5, 6, 7, 8],
    "Marks": [50, 55, 60, 65, 70, 80, 90]
}

df = pd.DataFrame(data)

print("Dataset:\n")
print(df)

# Step 2: Define features (X) and label (y)
X = df[["Study_Hours"]]
y = df["Marks"]

# Step 3: Train Linear Regression model
model = LinearRegression()
model.fit(X, y)

# Step 4: Predict marks for new input
new_hours = [[6.5]]
predicted_marks = model.predict(new_hours)

print("\nPredicted Marks for 6.5 hours of study:", predicted_marks[0])

# Step 5: Plot graph
plt.scatter(X, y, color='blue', label="Actual Data")
plt.plot(X, model.predict(X), color='red', label="Regression Line")
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.title("Study Hours vs Marks")
plt.legend()
plt.show()