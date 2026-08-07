# Extracted from chapters/6/chapter6.tex:580-605
# Label: lst:ch6-detecting-multimodality-without-eyeballing-every
# Caption: Detecting multimodality without eyeballing every column

def dip_candidates(df: pd.DataFrame, value: str, by: str,
                   grid: int = 200) -> pd.DataFrame:
    """Flag groups whose ECDF has a visible flat region.

    A flat stretch in the ECDF means a range with almost no mass:
    a gap between modes. This is a crude screen, not a formal test,
    and its purpose is to tell you which of 800 pens to look at.
    """
    rows = []
    for key, grp in df.groupby(by, observed=True):
        x, y = ecdf(grp[value])
        if len(x) < 100:
            continue
        xs = np.linspace(x.min(), x.max(), grid)
        ys = np.interp(xs, x, y)
        # Largest proportion of the range crossed with < 2% of mass.
        gaps = np.diff(ys)
        rows.append({by: key, "n": len(x), "largest_gap": gaps.max()})
    return (pd.DataFrame(rows)
              .sort_values("largest_gap", ascending=False)
              .head(20))

print(dip_candidates(readings.query("sensor == 'temperature'"),
                     value="value", by="pen_id"))
