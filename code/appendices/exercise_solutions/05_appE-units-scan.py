# Scanning weekly medians for an integer log step
# Appendix (exercise-solutions), listing lst:appE-units-scan

import numpy as np
import pandas as pd

def unit_change_scan(feed: pd.DataFrame, value="qty", ts="ts_local"):
    """Find the week where log10(median) steps by ~an integer.

    Real regime changes in feed are tens of percent. A step of
    x1000 is not biology; it is a units decision made upstream
    and communicated to nobody.
    """
    weekly = (feed.set_index(ts)[value]
                  .resample("W").median().dropna())
    log_step = np.log10(weekly).diff()

    hit = log_step.abs().idxmax()
    return {"week": hit.date(),
            "log10_ratio": round(float(log_step.loc[hit]), 2),
            "factor": round(10 ** abs(log_step.loc[hit]))}

print(unit_change_scan(feed_events))
