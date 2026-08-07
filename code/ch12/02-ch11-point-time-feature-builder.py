# Extracted from chapters/12/chapter12.tex:128-152
# Label: lst:ch11-point-time-feature-builder
# Caption: A point-in-time feature builder

def features_as_of(df, entity, event_ts, ingest_ts, decision_time,
                   lookback="30D"):
    """Aggregate only what had arrived by decision_time.

    Two filters, and both are necessary. The event filter stops you
    using the future. The ingestion filter stops you using the past
    that had not yet been delivered, which is the violation that
    survives most reviews because the code looks causal.
    """
    window_start = decision_time - pd.Timedelta(lookback)
    visible = df[
        (df[ingest_ts] <= decision_time) &          # had arrived
        (df[event_ts] > window_start) &             # within lookback
        (df[event_ts] <= decision_time)             # not the future
    ]
    return (visible.groupby(entity, observed=True)
                   .agg(median_value=("value", "median"),
                        n_readings=("value", "size"),
                        pct_missing=("value", lambda s: s.isna().mean()))
                   .assign(as_of=decision_time))

feat = features_as_of(readings, "pen_id", "ts_utc", "ingested_at",
                      pd.Timestamp("2025-06-15", tz="UTC"))
