# House Price Predictor (Linear Regression)

import numpy as np
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

# Step 1: Dataset (House Size vs Price)
house_size = np.array([1000, 1500, 2000, 2500, 3000]).reshape(-1, 1)
price = np.array([200000, 300000, 400000, 500000, 600000])

# Step 2: Train model
model = LinearRegression()
model.fit(house_size, price)

# Step 3: Predict new value
new_size = np.array([[1800]])
predicted_price = model.predict(new_size)

print("Predicted price for 1800 sq ft:", predicted_price[0])

# Step 4: Visualization
plt.scatter(house_size, price, color='blue', label="Actual Data")
plt.plot(house_size, model.predict(house_size), color='red', label="Regression Line")
plt.xlabel("House Size (sq ft)")
plt.ylabel("Price")
plt.title("House Price Prediction")
plt.legend()
plt.show()