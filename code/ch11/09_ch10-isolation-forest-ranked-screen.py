# Isolation Forest as a ranked multivariate screen
# Chapter 11, listing lst:ch10-isolation-forest-ranked-screen

from sklearn.ensemble import IsolationForest

def isolation_screen(df, cols, top_n=50, seed=SEED):
    """Rank rows by isolation score; return the top of the ranking.

    Deliberately NO contamination parameter. Setting contamination=0.05
    decides in advance that 5% of rows are anomalous, which is the
    conclusion smuggled into the configuration. Rank instead, and let
    the score gap and your own inspection decide where 'anomalous'
    stops.
    """
    X = df[cols].dropna()
    forest = IsolationForest(n_estimators=300, random_state=seed)
    forest.fit(X)
    # decision_function: lower means more isolated, hence more anomalous
    scores = pd.Series(-forest.decision_function(X), index=X.index)
    return df.loc[scores.nlargest(top_n).index].assign(
        iso_score=scores.nlargest(top_n))

suspects = isolation_screen(
    pen_day, ["oxygen", "temperature", "feed_kg", "mortality"])
