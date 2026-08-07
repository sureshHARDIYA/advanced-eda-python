# Extracted from chapters/12/chapter12.tex:156-173
# Label: lst:ch11-measuring-how-much-feature-was
# Caption: Measuring how much a feature was flattered by late data

def leakage_cost(df, entity, event_ts, ingest_ts, decision_time, **kw):
    """Compare point-in-time features against naive ones.

    The naive version ignores arrival and is what most pipelines
    compute. The difference is the size of the illusion your backtest
    would have contained.
    """
    honest = features_as_of(df, entity, event_ts, ingest_ts,
                            decision_time, **kw)
    naive = features_as_of(df.assign(**{ingest_ts: df[event_ts]}),
                           entity, event_ts, event_ts,
                           decision_time, **kw)
    joined = honest.join(naive, rsuffix="_naive")
    joined["median_gap"] = (joined["median_value_naive"]
                            - joined["median_value"])
    return joined.sort_values("median_gap", key=abs, ascending=False)
