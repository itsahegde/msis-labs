# KMeans using elbow method using mall dataset
import pandas as pd
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

df = pd.read_csv(r"D:\msis-labs\msis-labs\aml-lab\projects\data\Mall_Customers.csv")
x = df.iloc[:, [3, 4]].values

wccs = []

for i in range(1, 10):
    kmeans = KMeans(n_clusters=i, init='k-means++', max_iter=300, random_state=67)
    kmeans.fit(x)
    wccs.append(kmeans.inertia_)

# plt.plot(range(1, 10), wccs)
# plt.show()

kmeans = KMeans(n_clusters=5, init='k-means++', max_iter=300, random_state=67)
ykmeans  = kmeans.fit_predict(x)

print(ykmeans)

colors = ['orange', 'blue', 'pink', 'yellow', 'green']
for i in range(5):
    plt.scatter(x[ykmeans==i, 0], x[ykmeans==i, 1], c=colors[i], s=100)

centroids = kmeans.cluster_centers_

plt.scatter(centroids[:, 0], centroids[:, 1], c='black', marker='+')

plt.show()

import scipy.cluster.hierarchy as sch

dendrogram = sch.dendrogram(sch.linkage(x, method='ward'))
plt.title('Dendrogram')
plt.xlabel('customers')
plt.ylabel('distances')
plt.show()


from sklearn.cluster import AgglomerativeClustering

hc = AgglomerativeClustering(n_clusters=5, metric="euclidean", linkage="ward")
y_hc = hc.fit_predict(x)
print(y_hc)

for i in range(5):
    plt.scatter(x[y_hc==i, 0], x[y_hc==i, 1], s=50, c=colors[i])
plt.show()


from sklearn.metrics import silhouette_samples, silhouette_score

silhouette_avg = silhouette_score(x, ykmeans)
silhouette_scores = silhouette_samples(x, ykmeans)
print('Silhouette score for each point: ', silhouette_scores)
print('Avg Silhouette Score: ', silhouette_avg)