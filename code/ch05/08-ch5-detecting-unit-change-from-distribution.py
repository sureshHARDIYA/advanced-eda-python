# Extracted from chapters/5/chapter5.tex:436-457
# Label: lst:ch5-detecting-unit-change-from-distribution
# Caption: Detecting a unit change from the distribution, not the schema

import numpy as np

def unit_change_scan(df: pd.DataFrame, value: str, ts: str,
                     freq: str = "W") -> pd.DataFrame:
    """Week-over-week ratio of medians, to expose step changes.

    A units change shows up as a sudden multiplicative jump, typically
    by a factor near a power of ten. Real behavioural change is almost
    never that abrupt or that round.
    """
    weekly = (df.set_index(ts)[value]
                .resample(freq).median()
                .to_frame("median"))
    weekly["ratio"] = weekly["median"] / weekly["median"].shift(1)
    weekly["log10_ratio"] = np.log10(weekly["ratio"])
    return weekly[weekly["ratio"].notna()].sort_values(
        "log10_ratio", key=np.abs, ascending=False
    ).head(10)

print(unit_change_scan(feed_events, value="qty", ts="ts_local"))
