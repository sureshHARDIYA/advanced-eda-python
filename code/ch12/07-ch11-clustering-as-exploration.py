# Extracted from chapters/12/chapter12.tex:381-400
# Label: lst:ch11-clustering-as-exploration
# Caption: Clustering as exploration, not final truth

from sklearn.cluster import MiniBatchKMeans
from sklearn.preprocessing import StandardScaler

features = ["oxygen_median_7d", "feed_kg_7d", "mortality_7d"]
X = frame[features].dropna()

scaled = StandardScaler().fit_transform(X)
clusters = MiniBatchKMeans(
    n_clusters=6,
    random_state=SEED,
    n_init="auto",
).fit_predict(scaled)

cluster_profile = (
    X.assign(cluster=clusters)
     .groupby("cluster")
     .agg(["size", "median", "mean"])
)
