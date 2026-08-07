# Extracted from chapters/11/chapter11.tex:63-88
# Label: lst:ch10-bootstrap-works-any-statistic
# Caption: A bootstrap that works on any statistic

import numpy as np
import pandas as pd

def bootstrap_ci(x, statistic=np.median, n_boot=2000,
                 alpha=0.05, seed=SEED):
    """Percentile bootstrap interval for any statistic.

    Works for the median, a quantile, a difference between groups, or
    an arbitrary function. That generality is the point: you do not
    need a formula for the standard error of a 95th percentile.
    """
    rng = np.random.default_rng(seed)
    x = np.asarray(pd.Series(x).dropna())
    n = len(x)
    if n < 30:
        raise ValueError(f"n={n} is too small for a stable bootstrap")

    idx = rng.integers(0, n, size=(n_boot, n))
    stats = np.apply_along_axis(statistic, 1, x[idx])
    lo, hi = np.quantile(stats, [alpha / 2, 1 - alpha / 2])
    return {"estimate": statistic(x), "lo": lo, "hi": hi,
            "width": hi - lo, "n": n}

print(bootstrap_ci(readings.query("sensor=='oxygen'")["value"]))
