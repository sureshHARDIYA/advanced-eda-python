# Extracted from chapters/6/chapter6.tex:706-724
# Label: lst:ch6-quantile-by-quantile-comparison-two
# Caption: Quantile-by-quantile comparison of two segments

def quantile_shift(a: pd.Series, b: pd.Series,
                   qs=np.arange(0.05, 1.0, 0.05)) -> pd.DataFrame:
    """Where in the distribution do two segments differ?

    A shift concentrated in the upper quantiles means something very
    different from a uniform shift, and a mean comparison cannot tell
    them apart. This is the cheapest way to see which it is.
    """
    qa, qb = a.quantile(qs), b.quantile(qs)
    return pd.DataFrame({
        "quantile": qs, "a": qa.to_numpy(), "b": qb.to_numpy(),
        "diff": qb.to_numpy() - qa.to_numpy(),
    })

north = readings.query("site_id == 'NO-TR'")["value"]
west = readings.query("site_id == 'NO-VE'")["value"]
print(quantile_shift(north, west))
