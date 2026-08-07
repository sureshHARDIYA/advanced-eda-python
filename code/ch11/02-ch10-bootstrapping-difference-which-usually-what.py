# Extracted from chapters/11/chapter11.tex:92-112
# Label: lst:ch10-bootstrapping-difference-which-usually-what
# Caption: Bootstrapping a difference, which is usually what you want

def bootstrap_diff(a, b, statistic=np.median, n_boot=2000,
                   alpha=0.05, seed=SEED):
    """Interval for the difference between two groups.

    If the interval excludes zero, the difference survives resampling.
    Report the interval, not a verdict: 'between 0.4 and 1.9 mg/L'
    tells a decision-maker something, 'p < 0.05' does not.
    """
    rng = np.random.default_rng(seed)
    a = np.asarray(pd.Series(a).dropna())
    b = np.asarray(pd.Series(b).dropna())

    ia = rng.integers(0, len(a), size=(n_boot, len(a)))
    ib = rng.integers(0, len(b), size=(n_boot, len(b)))
    diffs = (np.apply_along_axis(statistic, 1, b[ib])
             - np.apply_along_axis(statistic, 1, a[ia]))
    lo, hi = np.quantile(diffs, [alpha / 2, 1 - alpha / 2])
    return {"diff": statistic(b) - statistic(a), "lo": lo, "hi": hi,
            "excludes_zero": (lo > 0) or (hi < 0)}
