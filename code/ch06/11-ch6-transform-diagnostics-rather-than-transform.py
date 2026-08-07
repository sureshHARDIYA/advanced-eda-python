# Extracted from chapters/6/chapter6.tex:659-688
# Label: lst:ch6-transform-diagnostics-rather-than-transform
# Caption: Transform diagnostics rather than transform by habit

def transform_report(s: pd.Series) -> pd.DataFrame:
    """Compare skew and tail weight under candidate transforms.

    Reports rather than chooses. A transform that reduces skew is not
    automatically right: it also changes what a difference means, and
    on the log scale a 'difference' is a ratio.
    """
    s = s.dropna()
    out = {"identity": s}
    if (s > 0).all():
        out["log"] = np.log(s)
        out["sqrt"] = np.sqrt(s)
    elif (s >= 0).all():
        out["log1p"] = np.log1p(s)
        out["sqrt"] = np.sqrt(s)

    rows = []
    for name, t in out.items():
        iqr = t.quantile(0.75) - t.quantile(0.25)
        rows.append({
            "transform": name,
            "skew": t.skew(),
            "sd_to_mad": t.std() / (1.4826 * (t - t.median()).abs().median()),
            "upper_tail_iqr": (t.quantile(0.99) - t.median()) / iqr,
        })
    return pd.DataFrame(rows)

print(transform_report(feed_events["qty_kg"]))
