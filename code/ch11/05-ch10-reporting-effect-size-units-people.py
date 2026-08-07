# Extracted from chapters/11/chapter11.tex:231-253
# Label: lst:ch10-reporting-effect-size-units-people
# Caption: Reporting effect size in units people can act on

def effect_size(a, b) -> dict:
    """Absolute difference, relative difference, and a robust
    standardised effect.

    The robust Cohen's d replaces the pooled standard deviation with
    the pooled scaled MAD, for the reasons Chapter 6 gave. On
    contaminated data the classical version understates the effect
    because the denominator is inflated.
    """
    a = pd.Series(a).dropna()
    b = pd.Series(b).dropna()
    ma, mb = a.median(), b.median()
    mad = lambda s: 1.4826 * (s - s.median()).abs().median()
    pooled = np.sqrt((mad(a) ** 2 + mad(b) ** 2) / 2)

    return {
        "median_a": ma, "median_b": mb,
        "absolute_diff": mb - ma,
        "relative_diff_pct": 100 * (mb - ma) / ma if ma else np.nan,
        "robust_d": (mb - ma) / pooled if pooled else np.nan,
    }
