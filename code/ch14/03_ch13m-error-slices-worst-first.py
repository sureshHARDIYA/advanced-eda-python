# Slice the errors, worst first, with support counts
# Chapter 14, listing lst:ch13m-error-slices-worst-first

def error_slices(df, err: str, dims: list[str], min_n=50) -> pd.DataFrame:
    """Median absolute error per slice, worst first.

    Carrying n per slice is not optional: the worst-looking slice is
    often the thinnest one, which is a sampling story, not a model
    story. The robust statistics are Chapter 6's, for Chapter 6's
    reasons -- error distributions have tails too.
    """
    rows = []
    for d in dims:
        g = df.groupby(d, observed=True)[err]
        s = pd.DataFrame({
            "dim": d, "level": g.median().index.astype(str),
            "median_abs_err": g.apply(lambda e: e.abs().median()).to_numpy(),
            "n": g.size().to_numpy(),
        })
        rows.append(s[s["n"] >= min_n])
    out = pd.concat(rows)
    overall = df[err].abs().median()
    out["vs_overall"] = (out["median_abs_err"] / overall).round(2)
    return out.sort_values("vs_overall", ascending=False)

pen_day["err"] = pen_day["growth_gpd"] - pen_day["pred"]
print(error_slices(pen_day, "err",
                   dims=["site_id", "month", "is_new_site", "sensor_serial"]))
