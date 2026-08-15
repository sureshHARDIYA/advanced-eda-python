# Benjamini-Hochberg on a screen of many comparisons
# Chapter 11, listing lst:ch10-benjamini-hochberg-screen-many-comparisons

def fdr_control(pvalues: pd.Series, q: float = 0.10) -> pd.DataFrame:
    """Benjamini-Hochberg: bound the expected false discovery rate.

    q=0.10 means: of the findings this returns, roughly 10% are
    expected to be false. For exploration that is a reasonable trade,
    and far more useful than Bonferroni, which at m=435 would demand
    p < 0.000115 and reject everything real along with everything false.
    """
    p = pvalues.dropna().sort_values()
    m = len(p)
    ranks = np.arange(1, m + 1)
    threshold = q * ranks / m
    passing = p.to_numpy() <= threshold
    cutoff_idx = np.max(np.where(passing)[0]) if passing.any() else -1

    return pd.DataFrame({
        "comparison": p.index, "p": p.to_numpy(),
        "bh_threshold": threshold,
        "significant": ranks <= (cutoff_idx + 1),
    })
