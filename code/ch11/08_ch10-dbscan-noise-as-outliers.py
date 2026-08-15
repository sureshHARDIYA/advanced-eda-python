# DBSCAN: outliers as the points no cluster wants
# Chapter 11, listing lst:ch10-dbscan-noise-as-outliers

from sklearn.cluster import DBSCAN
from sklearn.preprocessing import RobustScaler

def dbscan_outliers(df, cols, eps=0.7, min_samples=25):
    """Label rows that no cluster claims.

    Two decisions matter more than the algorithm. First, scale with
    a ROBUST scaler: DBSCAN measures distance, and one heavy-tailed
    column otherwise owns the metric. Second, eps is not tunable by
    intuition -- sweep it and watch the noise fraction; the stable
    plateau is your answer.
    """
    X = df[cols].dropna()
    Xs = RobustScaler().fit_transform(X)   # median/IQR, per Chapter 6
    labels = DBSCAN(eps=eps, min_samples=min_samples).fit_predict(Xs)
    flags = pd.Series(labels == -1, index=X.index, name="dbscan_noise")
    return flags.reindex(df.index, fill_value=False)

pen_day = (oxy_temp.groupby(["pen_id", "date"], observed=True)
           [["oxygen", "temperature"]].median().reset_index())
pen_day["flag"] = dbscan_outliers(pen_day, ["oxygen", "temperature"])
print(pen_day["flag"].mean())   # noise fraction: expect a few percent
