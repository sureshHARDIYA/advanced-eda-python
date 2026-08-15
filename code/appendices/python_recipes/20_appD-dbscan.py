# DBSCAN noise flags on robust-scaled features
# Appendix (python-recipes), listing lst:appD-dbscan

def dbscan_noise(df, cols, eps=0.5, min_samples=10):
    """Scale with medians and IQRs before clustering; standard
    scaling lets the outliers you are hunting set the scale,
    hiding themselves in the process."""
    from sklearn.preprocessing import RobustScaler
    from sklearn.cluster import DBSCAN
    X = df[cols].dropna()
    scaled = RobustScaler().fit_transform(X)
    labels = DBSCAN(eps=eps, min_samples=min_samples).fit_predict(scaled)
    noise = pd.Series(labels, index=X.index).eq(-1)
    print(f"{noise.sum():,} noise points ({100 * noise.mean():.2f}%)")
    return df.loc[noise[noise].index]
