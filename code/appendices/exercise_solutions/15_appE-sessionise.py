# Session counts across four gap thresholds
# Appendix (exercise-solutions), listing lst:appE-sessionise

import pandas as pd

def sessionise(feed: pd.DataFrame, gap: str) -> pd.Series:
    """New session when the gap to the previous event at the same
    pen exceeds the threshold. Cumulative sum turns booleans into
    session ids, the standard idiom."""
    df = feed.sort_values(["pen_id", "ts_local"])
    prev = df.groupby("pen_id", observed=True)["ts_local"].shift()
    new = (df["ts_local"] - prev) > pd.Timedelta(gap)
    return new.fillna(True).cumsum()

rows = []
for gap in ["15min", "30min", "60min", "120min"]:
    sid = sessionise(feed_events, gap)
    per = feed_events.groupby(sid).size()
    rows.append({"gap": gap, "n_sessions": sid.nunique(),
                 "median_events_per_session": per.median()})
print(pd.DataFrame(rows))
