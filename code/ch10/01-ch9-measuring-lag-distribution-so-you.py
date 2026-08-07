# Extracted from chapters/10/chapter10.tex:55-69
# Label: lst:ch9-measuring-lag-distribution-so-you
# Caption: Measuring the lag distribution, so you know what to trust

import pandas as pd

def arrival_lag(df: pd.DataFrame, event: str, ingest: str) -> pd.Series:
    """Quantiles of the event-to-ingestion delay.

    The high quantiles are what matter. A median lag of 4 minutes is
    irrelevant if the 99th percentile is 3 days: it is the tail that
    determines how long you must wait before a period is complete.
    """
    lag = (df[ingest] - df[event]).dropna()
    return lag.quantile([0.5, 0.9, 0.95, 0.99, 0.999])

print(arrival_lag(feed_events, "ts_utc", "ingested_at"))
