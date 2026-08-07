# Extracted from chapters/11/chapter11.tex:329-348
# Label: lst:ch10-outliers-relative-context-rather-than
# Caption: Outliers relative to context rather than globally

def contextual_outliers(df, value, context: list[str],
                        threshold=3.5, min_n=50):
    """Apply the robust rule within each context group.

    Global rules find only globally extreme values. Most operationally
    interesting anomalies are locally extreme: normal for the fleet,
    impossible for this pen in this month.
    """
    def flag(g):
        if len(g) < min_n:
            return pd.Series(False, index=g.index)
        return robust_outliers(g[value], threshold)

    return df.groupby(context, observed=True, group_keys=False).apply(flag)

flags = contextual_outliers(
    readings, "value", context=["sensor", "site_id", readings["ts_utc"].dt.month]
)
