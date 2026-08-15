# A permutation test for any statistic
# Chapter 12, listing lst:ch12h-permutation-test-any-statistic

import numpy as np
import pandas as pd
from scipy import stats

def permutation_test(a, b, statistic=np.median, n_perm=5000, seed=SEED):
    """Two-sided permutation test for a difference in any statistic.

    Under the null the labels are exchangeable, so the null
    distribution is built by shuffling them. This is the test the
    classical ones approximate; use it directly when n allows.
    """
    rng = np.random.default_rng(seed)
    a = np.asarray(pd.Series(a).dropna())
    b = np.asarray(pd.Series(b).dropna())
    observed = statistic(b) - statistic(a)

    pooled = np.concatenate([a, b])
    n_a = len(a)
    null = np.empty(n_perm)
    for i in range(n_perm):
        rng.shuffle(pooled)
        null[i] = statistic(pooled[n_a:]) - statistic(pooled[:n_a])

    p = (np.abs(null) >= abs(observed)).mean()
    return {"observed": observed, "p": p,
            "null_lo": np.quantile(null, 0.025),
            "null_hi": np.quantile(null, 0.975)}

oxy = readings.query("sensor == 'oxygen'")
site_a = oxy.query("site_id == 'S01'")["value"]
site_b = oxy.query("site_id == 'S03'")["value"]
print(permutation_test(site_a, site_b))
