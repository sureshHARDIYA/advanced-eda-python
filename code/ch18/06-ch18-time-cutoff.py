# Extracted from chapters/18/chapter18.tex:219-238
# Label: lst:ch18-time-cutoff
# Caption: Recording the freshness cutoff before analysis

import json

def apply_freshness_cutoff(feed: pd.DataFrame) -> pd.DataFrame:
    max_event_time = feed["ts_utc"].max()
    cutoff = max_event_time - pd.Timedelta("3D")

    record = {
        "max_event_time": max_event_time.isoformat(),
        "analysis_cutoff": cutoff.isoformat(),
        "excluded_tail": "3D",
        "reason": "late-arriving feed events make the most recent period incomplete",
    }

    Path("reports/ch18/04_time_cutoffs.json").write_text(
        json.dumps(record, indent=2) + "\n",
        encoding="utf-8",
    )
    return feed.loc[feed["ts_utc"] <= cutoff].copy()
