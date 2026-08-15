# Mark incomplete recent buckets
# Appendix (eda-cheatsheets), listing lst:app-cheat-time-code

daily = (
    events.assign(day=events["event_ts"].dt.floor("D"))
          .groupby("day", observed=True)
          .size()
          .rename("rows")
          .to_frame()
)

latest_arrival = events["ingested_at"].max()
daily["age_days"] = (latest_arrival - daily.index).days
daily["is_incomplete_tail"] = daily["age_days"] < 3
