# Extracted from appendices/python-recipes.tex:124-138
# Label: lst:appD-tz
# Caption: Localise wall-clock times, surfacing DST problems

def to_utc(df, ts, tz_col):
    """Per-timezone localisation; ambiguous and nonexistent become NaT."""
    pieces = []
    for tz, grp in df.groupby(tz_col, observed=True):
        local = pd.to_datetime(grp[ts])
        utc = (local.dt.tz_localize(tz, ambiguous="NaT", nonexistent="NaT")
                    .dt.tz_convert("UTC"))
        pieces.append(grp.assign(ts_utc=utc))
    out = pd.concat(pieces).sort_index()
    bad = out["ts_utc"].isna().sum()
    if bad:
        print(f"WARNING: {bad:,} unresolvable timestamps under DST")
    return out
