# Extracted from appendices/python-recipes.tex:221-233
# Label: lst:appD-asof
# Caption: Point-in-time feature aggregation

def features_as_of(df, entity, event_ts, ingest_ts, decision_time,
                   lookback="30D"):
    """Aggregate only what had ARRIVED by decision_time."""
    start = decision_time - pd.Timedelta(lookback)
    visible = df[(df[ingest_ts] <= decision_time) &
                 (df[event_ts] > start) &
                 (df[event_ts] <= decision_time)]
    return (visible.groupby(entity, observed=True)
                   .agg(median_value=("value", "median"),
                        n=("value", "size"))
                   .assign(as_of=decision_time))
