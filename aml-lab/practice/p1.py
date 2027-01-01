import math
import numpy as np

def euclidean_distance(p1, p2):
    return math.sqrt(sum([(p1[i]-p2[i])**2 for i in range(len(p1))]))

def manhattan_distance(p1, p2):
    return sum(abs(p1[i]-p2[i]) for i in range(len(p1)))

def cosine_similarity(a, b):
    return (np.dot(a, b))/(np.linalg.norm(a)*np.linalg.norm(b))


p1 = [1, 2, 3]
p2 = [5, 6, 7]
#print(round(euclidean_distance(p1, p2), 2))
#print(round(manhattan_distance(p1, p2), 2))
#print(cosine_similarity(np.array([1, 0, 0, 1]), np.array([0, 1, 1, 1])))

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.cluster import KMeans

dataset = pd.read_csv(r'aml-lab\projects\data\Mall_Customers.csv')
x = dataset.iloc[:, [3, 4]].values

wccs = []
for i in range(1, 11):
    kmeans = KMeans(n_clusters=i, init='k-means++', max_iter=300, n_init=10, random_state=67)
    kmeans.fit(x)
    wccs.append(kmeans.inertia_)
plt.plot(range(1, 11), wccs)
plt.title('Elbow method')
plt.xlabel('No of clusters')
plt.ylabel('WCCS')
plt.show()

kmeans = KMeans(n_clusters = 5, init='k-means++', n_init=10, max_iter=300, random_state=67)
y_kmeans = kmeans.fit_predict(x)


colors = ['red', 'blue', 'green', 'yellow', 'orange']
for i in range(5):
    plt.scatter(x[y_kmeans==i, 0], x[y_kmeans==i, 1], s=50, c=colors[i])

plt.scatter(kmeans.cluster_centers_[:, 0], kmeans.cluster_centers_[:, 1], s=300, c='black', marker='+', edgecolors='black')

plt.title('K-Means Clusters (k=5)')
plt.xlabel('Annual Income (k$)')
plt.ylabel('Spending Score (1-100)')
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()

import scipy.cluster.hierarchy as sch

dendrogram = sch.dendrogram(sch.linkage (x, method = "ward"))

plt.title('Dendrogram method')
plt.xlabel('Customers')
plt.ylabel('Euclidean distance')
plt.show()

from sklearn.cluster import AgglomerativeClustering

hc = AgglomerativeClustering(n_clusters=5, metric='euclidean', linkage='ward')
y_hc = hc.fit_predict(x)
print(y_hc)

for i in range(5):
    plt.scatter(x[y_hc==i, 0], x[y_hc==i, 1], c=colors[i], s=100)
plt.show()