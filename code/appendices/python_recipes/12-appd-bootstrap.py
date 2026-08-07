# Extracted from appendices/python-recipes.tex:177-188
# Label: lst:appD-bootstrap
# Caption: Percentile bootstrap for any statistic

def bootstrap_ci(x, statistic=np.median, n_boot=2000, alpha=0.05):
    """Interval without deriving a sampling distribution."""
    rng = np.random.default_rng(SEED)
    x = np.asarray(pd.Series(x).dropna())
    if len(x) < 30:
        raise ValueError(f"n={len(x)} too small for a stable bootstrap")
    idx = rng.integers(0, len(x), size=(n_boot, len(x)))
    stats = np.apply_along_axis(statistic, 1, x[idx])
    lo, hi = np.quantile(stats, [alpha / 2, 1 - alpha / 2])
    return {"estimate": statistic(x), "lo": lo, "hi": hi}
