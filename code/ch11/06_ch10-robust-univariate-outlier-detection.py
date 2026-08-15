# Robust univariate outlier detection
# Chapter 11, listing lst:ch10-robust-univariate-outlier-detection

def robust_outliers(s: pd.Series, threshold: float = 3.5) -> pd.Series:
    """Modified z-score using the MAD.

    The classical z-score uses mean and sd, both with breakdown point
    1/n, so a cluster of outliers inflates the denominator and masks
    itself. The MAD version does not suffer this, which is why the
    classical version so often finds nothing on genuinely dirty data.
    """
    med = s.median()
    mad = (s - med).abs().median()
    if mad == 0:
        return pd.Series(False, index=s.index)
    return (0.6745 * (s - med) / mad).abs() > threshold
