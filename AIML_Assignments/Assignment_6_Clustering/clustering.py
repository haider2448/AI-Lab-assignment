"""
Practical Assignment 6: Clustering Algorithms
KMeans, Agglomerative Clustering and DBSCAN on the Iris dataset, evaluated
with silhouette score and Davies-Bouldin index plus visual inspection.

Name: Haider Shikalgar
"""
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans, AgglomerativeClustering, DBSCAN
from sklearn.metrics import silhouette_score, davies_bouldin_score
import matplotlib.pyplot as plt

iris = load_iris()
data = pd.DataFrame(iris.data, columns=iris.feature_names)

scaler = StandardScaler()
scaled_data = scaler.fit_transform(data)

kmeans = KMeans(n_clusters=3)
kmeans_labels = kmeans.fit_predict(scaled_data)

agg = AgglomerativeClustering(n_clusters=3)
agg_labels = agg.fit_predict(scaled_data)

dbscan = DBSCAN(eps=0.6, min_samples=5)
dbscan_labels = dbscan.fit_predict(scaled_data)


def evaluate_clustering(name, labels, data):
    if len(set(labels)) > 1:
        sil = silhouette_score(data, labels)
        db = davies_bouldin_score(data, labels)
    else:
        sil = None
        db = None
    return [name, sil, db]


results = []
results.append(evaluate_clustering("KMeans", kmeans_labels, scaled_data))
results.append(evaluate_clustering("Agglomerative", agg_labels, scaled_data))
results.append(evaluate_clustering("DBSCAN", dbscan_labels, scaled_data))

results_df = pd.DataFrame(results, columns=["Model", "Silhouette Score", "Davies-Bouldin Index"])
print(results_df)

plt.figure(figsize=(14, 4))

plt.subplot(1, 3, 1)
plt.scatter(scaled_data[:, 0], scaled_data[:, 1], c=kmeans_labels)
plt.title("KMeans Clustering")

plt.subplot(1, 3, 2)
plt.scatter(scaled_data[:, 0], scaled_data[:, 1], c=agg_labels)
plt.title("Agglomerative Clustering")

plt.subplot(1, 3, 3)
plt.scatter(scaled_data[:, 0], scaled_data[:, 1], c=dbscan_labels)
plt.title("DBSCAN Clustering")

plt.tight_layout()
plt.show()
