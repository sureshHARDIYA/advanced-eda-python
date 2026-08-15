# Isolation Forest as a ranking, not a classifier
# Appendix (python-recipes), listing lst:appD-isoforest

def isoforest_rank(df, cols, top_n=20):
    """Rank rows by isolation score WITHOUT the contamination
    parameter, which smuggles in an answer (the outlier rate)
    that the data was supposed to provide."""
    from sklearn.ensemble import IsolationForest
    X = df[cols].dropna()
    forest = IsolationForest(random_state=SEED).fit(X)
    scores = pd.Series(forest.decision_function(X), index=X.index)
    return df.loc[scores.nsmallest(top_n).index].assign(
        iso_score=scores.nsmallest(top_n))

# isoforest_rank(readings, cols=["value"], top_n=20)
