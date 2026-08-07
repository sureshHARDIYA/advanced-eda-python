# Extracted from chapters/5/chapter5.tex:530-553
# Label: lst:ch5-localising-ambiguous-nonexistent-wall-clock
# Caption: Localising ambiguous and nonexistent wall-clock times

def to_utc(df: pd.DataFrame, ts: str, tz_col: str) -> pd.DataFrame:
    """Convert site-local wall-clock times to UTC, per site.

    ambiguous='NaT' and nonexistent='NaT' make DST problems visible
    rather than silently resolving them to one of two plausible
    instants. A NaT you can count is better than a wrong timestamp
    you cannot.
    """
    out = df.copy()
    pieces = []
    for tz, grp in out.groupby(tz_col, observed=True):
        local = pd.to_datetime(grp[ts])
        utc = (local.dt.tz_localize(tz, ambiguous="NaT", nonexistent="NaT")
                    .dt.tz_convert("UTC"))
        pieces.append(grp.assign(ts_utc=utc))
    out = pd.concat(pieces).sort_index()

    bad = out["ts_utc"].isna().sum()
    if bad:
        print(f"WARNING: {bad:,} timestamps are ambiguous or nonexistent "
              "under DST. These are unresolvable from the data alone.")
    return out
