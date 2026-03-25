# Customer Segmentation using K-Means

import numpy as np
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

# Step 1: Dataset (Income vs Spending Score)
data = np.array([
    [15, 39],
    [16, 81],
    [17, 6],
    [18, 77],
    [19, 40],
    [20, 76],
    [21, 6],
    [22, 94],
    [23, 3],
    [24, 72]
])

# Step 2: Apply K-Means
kmeans = KMeans(n_clusters=3, random_state=0)
kmeans.fit(data)

# Step 3: Get clusters
labels = kmeans.labels_

# Step 4: Plot clusters
plt.scatter(data[:, 0], data[:, 1], c=labels, cmap='viridis')
plt.scatter(kmeans.cluster_centers_[:, 0], kmeans.cluster_centers_[:, 1],
            color='red', marker='X', s=200, label='Centroids')

plt.xlabel("Income")
plt.ylabel("Spending Score")
plt.title("Customer Segmentation")
plt.legend()
plt.show()