# Extracted from chapters/10/chapter10.tex:280-304
# Label: lst:ch9-simple-robust-changepoint-screen
# Caption: A simple, robust changepoint screen

import numpy as np

def changepoint_scan(s: pd.Series, window: int = 28,
                     min_shift_mads: float = 3.0) -> pd.DataFrame:
    """Compare rolling medians before and after each candidate point.

    Expressed in MAD units so the threshold means the same thing on
    every series, following Chapter 6. Crude compared with formal
    changepoint methods, and adequate for finding the handful of dates
    worth investigating.
    """
    med = s.rolling(window, min_periods=window // 2)
    before = med.median()
    after = s[::-1].rolling(window, min_periods=window // 2).median()[::-1]

    mad = (s - s.median()).abs().median() * 1.4826
    shift = (after - before) / (mad if mad else np.nan)

    out = pd.DataFrame({"before": before, "after": after,
                        "shift_mads": shift})
    return out[out["shift_mads"].abs() >= min_shift_mads].dropna()

print(changepoint_scan(daily_feed_kg).head(10))
