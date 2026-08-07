# Extracted from chapters/13/chapter13.tex:423-455
# Label: lst:ch12-sessionisation-by-inactivity-gap
# Caption: Sessionisation by inactivity gap

def sessionise(df, entity: str, ts: str, gap="30min") -> pd.DataFrame:
    """Assign session ids by inactivity gap within each entity.

    The gap threshold is arbitrary and consequential: it determines
    session count, duration, and events per session, which are usually
    the metrics people report. Put it in the contract and never derive
    it silently.
    """
    d = df.sort_values([entity, ts]).copy()
    delta = d.groupby(entity, observed=True)[ts].diff()
    new_session = delta.isna() | (delta > pd.Timedelta(gap))
    d["session_id"] = new_session.groupby(d[entity]).cumsum()
    return d

def gap_sensitivity(df, entity, ts, gaps=("5min","15min","30min","2h")):
    """How much does the session count depend on the threshold?

    If session count halves between 15 and 30 minutes, the metric is
    an artefact of the threshold rather than a property of behaviour,
    and reporting it without the threshold is meaningless.
    """
    rows = []
    for g in gaps:
        s = sessionise(df, entity, ts, gap=g)
        rows.append({
            "gap": g,
            "sessions": int(s.groupby([entity, "session_id"]).ngroups),
            "events_per_session": round(len(s) / max(s.groupby(
                [entity, "session_id"]).ngroups, 1), 2),
        })
    return pd.DataFrame(rows)
