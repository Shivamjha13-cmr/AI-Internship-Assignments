# Decision Tree Example (Play Outside Prediction)

from sklearn.tree import DecisionTreeClassifier
import pandas as pd

# Step 1: Dataset (Weather conditions)
data = {
    "Outlook": ["Sunny", "Sunny", "Overcast", "Rain", "Rain", "Rain", "Overcast", "Sunny"],
    "Temperature": ["Hot", "Hot", "Hot", "Mild", "Cool", "Cool", "Mild", "Cool"],
    "Humidity": ["High", "High", "High", "High", "Normal", "Normal", "Normal", "High"],
    "Wind": ["Weak", "Strong", "Weak", "Weak", "Weak", "Strong", "Strong", "Weak"],
    "Play": ["No", "No", "Yes", "Yes", "Yes", "No", "Yes", "No"]
}

df = pd.DataFrame(data)

# Step 2: Convert text → numbers (encoding)
df_encoded = pd.get_dummies(df.drop("Play", axis=1))

X = df_encoded
y = df["Play"]

# Step 3: Train Decision Tree
model = DecisionTreeClassifier()
model.fit(X, y)

# Step 4: Predict new data
test = pd.DataFrame([{
    "Outlook": "Sunny",
    "Temperature": "Cool",
    "Humidity": "High",
    "Wind": "Strong"
}])

test_encoded = pd.get_dummies(test)
test_encoded = test_encoded.reindex(columns=X.columns, fill_value=0)

prediction = model.predict(test_encoded)

print("Prediction (Play Outside?):", prediction[0])