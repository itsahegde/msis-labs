import matplotlib.pyplot as plt
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_samples, silhouette_score
import numpy as np


x = np.array([
    [1, 2], [2, 2], [2, 3],
    [8, 8], [9, 9]
])

kmeans = KMeans(n_clusters=2, random_state=67)
labels = kmeans.fit_predict(x)

silhouette_avg = silhouette_score(x, labels)
silhouette_samples_values = silhouette_samples(x, labels)

print("Cluster labels: ", labels)
print("Avg silhouette score: ", silhouette_avg)
print("Silhouette score per point: ", silhouette_samples_values)

centroids = kmeans.cluster_centers_
plt.scatter(x[:, 0], x[:, 1])
plt.scatter(centroids[:, 0], centroids[:, 1], c='red')
plt.show()