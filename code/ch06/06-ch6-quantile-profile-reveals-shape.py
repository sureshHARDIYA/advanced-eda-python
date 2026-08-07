# Extracted from chapters/6/chapter6.tex:412-433
# Label: lst:ch6-quantile-profile-reveals-shape
# Caption: A quantile profile that reveals shape

QUANTILES = [0.01, 0.05, 0.25, 0.50, 0.75, 0.95, 0.99]

def quantile_profile(df: pd.DataFrame, value: str,
                     by: str) -> pd.DataFrame:
    """Quantiles per group, plus tail-asymmetry diagnostics.

    The two ratio columns compare how far each tail sits from the
    median in IQR units. Symmetric data gives roughly equal values;
    a large gap is skew, and a very large one usually means the tail
    is a different population rather than the same one stretched.
    """
    q = (df.groupby(by, observed=True)[value]
           .quantile(QUANTILES).unstack())
    iqr = q[0.75] - q[0.25]
    q["upper_tail"] = (q[0.99] - q[0.50]) / iqr
    q["lower_tail"] = (q[0.50] - q[0.01]) / iqr
    q["asymmetry"] = q["upper_tail"] / q["lower_tail"]
    return q

print(quantile_profile(readings, value="value", by="sensor"))
