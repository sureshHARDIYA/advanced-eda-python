# Arrival lag and the completeness curve
# Appendix (exercise-solutions), listing lst:appE-completeness-curve

import numpy as np
import pandas as pd

def completeness_curve(feed: pd.DataFrame, max_lag_days=14):
    """Fraction of a day's events arrived, by days waited.

    Computed per event day, then summarised at p10 across days:
    the exclusion window must protect the slow days, not the mean.
    """
    lag = (feed["ingested_at"] - feed["ts_local"]).dt.total_seconds() / 86400
    day = feed["ts_local"].dt.normalize()

    rows = []
    for d in range(max_lag_days + 1):
        frac = (lag <= d).groupby(day).mean()
        rows.append({"lag_days": d,
                     "p10_completeness": frac.quantile(0.10)})
    curve = pd.DataFrame(rows)

    ready = curve[curve["p10_completeness"] >= 0.99]
    window = int(ready["lag_days"].min())
    return curve, window

curve, window = completeness_curve(feed_events)
print(curve.round(3)); print(f"exclusion window: {window} days")
