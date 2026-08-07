# Extracted from chapters/10/chapter10.tex:233-252
# Label: lst:ch9-decomposition-assumption-stated
# Caption: Decomposition, with the assumption stated

from statsmodels.tsa.seasonal import STL

def decompose(series: pd.Series, period: int = 7, robust: bool = True):
    """STL decomposition. robust=True downweights outliers.

    Use robust=True on operational data for the same reason Chapter 6
    defaulted to the median: a fortnight of sensor failure should not
    reshape the trend estimate for the whole year.
    """
    s = series.interpolate(limit=2)     # short gaps only, never long ones
    res = STL(s, period=period, robust=robust).fit()
    return pd.DataFrame({
        "observed": res.observed, "trend": res.trend,
        "seasonal": res.seasonal, "resid": res.resid,
    })

parts = decompose(daily_oxygen, period=7)
print(parts.tail())
