# KNN in Real Life (Recommendation Example)

from sklearn.neighbors import NearestNeighbors
import numpy as np

# Example dataset (user preferences: Action, Comedy, Drama)
data = np.array([
    [5, 3, 0],   # User 1
    [4, 4, 1],   # User 2
    [1, 0, 5],   # User 3
    [0, 1, 4]    # User 4
])

# Train model
model = NearestNeighbors(n_neighbors=2)
model.fit(data)

# New user (likes Action & Comedy)
new_user = np.array([[5, 4, 0]])

distances, indices = model.kneighbors(new_user)

print("Nearest Users (similar preferences):", indices)
print("Distances:", distances)