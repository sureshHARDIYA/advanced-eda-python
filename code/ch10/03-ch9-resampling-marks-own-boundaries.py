# Extracted from chapters/10/chapter10.tex:187-206
# Label: lst:ch9-resampling-marks-own-boundaries
# Caption: Resampling that marks its own boundaries

def safe_resample(df, ts, value, freq="D", agg="median",
                  exclude_incomplete_days=3):
    """Resample with partial buckets and stale tail marked, not dropped.

    Marking rather than dropping means the reader can see that the
    exclusion happened. Silently truncating a series is how a chart
    ends up disagreeing with a table nobody can reconcile.
    """
    s = (df.set_index(ts)[value].resample(freq).agg(agg))
    counts = df.set_index(ts)[value].resample(freq).size()

    out = pd.DataFrame({value: s, "n": counts})
    out["is_partial"] = False
    if len(out):
        out.iloc[0, out.columns.get_loc("is_partial")] = True
        cutoff = out.index.max() - pd.Timedelta(days=exclude_incomplete_days)
        out.loc[out.index > cutoff, "is_partial"] = True
    return out
