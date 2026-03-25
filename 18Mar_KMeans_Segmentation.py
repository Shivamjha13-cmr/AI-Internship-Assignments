# Customer Segmentation using K-Means (Advanced)

import pandas as pd
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

# Step 1: Dataset (Income vs Spending Score)
data = {
    "Income": [15, 16, 17, 18, 19, 20, 21, 22, 23, 24],
    "Spending": [39, 81, 6, 77, 40, 76, 6, 94, 3, 72]
}

df = pd.DataFrame(data)

print("Dataset:\n", df)

# Step 2: Apply K-Means
kmeans = KMeans(n_clusters=3, random_state=0)
df["Cluster"] = kmeans.fit_predict(df)

print("\nClustered Data:\n", df)

# Step 3: Plot clusters
plt.scatter(df["Income"], df["Spending"], c=df["Cluster"], cmap='viridis')

# Centroids
centroids = kmeans.cluster_centers_
plt.scatter(centroids[:, 0], centroids[:, 1],
            color='red', marker='X', s=200, label="Centroids")

plt.xlabel("Income")
plt.ylabel("Spending Score")
plt.title("Customer Segmentation (K-Means)")
plt.legend()
plt.show()