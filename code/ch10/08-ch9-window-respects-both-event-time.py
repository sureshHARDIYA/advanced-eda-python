# Extracted from chapters/10/chapter10.tex:401-417
# Label: lst:ch9-window-respects-both-event-time
# Caption: A window that respects both event time and arrival

def as_of_rolling(df, event, ingest, value, window="7D", as_of=None):
    """Rolling statistic using only what had ARRIVED by as_of.

    This is what a model in production would have seen. Compare it
    against the naive version to measure how much your backtest was
    flattered by data that arrived late.
    """
    as_of = as_of or df[ingest].max()
    known = df[df[ingest] <= as_of]
    s = known.set_index(event)[value].sort_index()
    return s.rolling(window).median()

naive = feed.set_index("ts_utc")["qty_kg"].rolling("7D").median()
honest = as_of_rolling(feed, "ts_utc", "ingested_at", "qty_kg",
                       as_of=pd.Timestamp("2025-06-15", tz="UTC"))
