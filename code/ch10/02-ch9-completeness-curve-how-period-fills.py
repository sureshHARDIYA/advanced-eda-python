# Extracted from chapters/10/chapter10.tex:73-96
# Label: lst:ch9-completeness-curve-how-period-fills
# Caption: The completeness curve: how a period fills in over time

def completeness_curve(df, event, ingest, freq="D", horizon_days=10):
    """For each age in days, the fraction of a period's events arrived.

    Read this as: 'a day is X% complete after N days'. It converts the
    vague instruction 'exclude recent data' into a specific number of
    days, which you can then put in the contract.
    """
    d = df[[event, ingest]].dropna().copy()
    d["period"] = d[event].dt.floor(freq)
    d["lag_days"] = (d[ingest] - d[event]).dt.total_seconds() / 86400

    totals = d.groupby("period").size()
    rows = []
    for age in range(horizon_days + 1):
        arrived = d[d["lag_days"] <= age].groupby("period").size()
        frac = (arrived / totals).dropna()
        rows.append({"age_days": age,
                     "median_completeness": frac.median(),
                     "p10_completeness": frac.quantile(0.10)})
    return pd.DataFrame(rows)

print(completeness_curve(feed_events, "ts_utc", "ingested_at"))
