# Four intervals for one difference
# Appendix (exercise-solutions), listing lst:appE-block-bootstrap

import numpy as np
import pandas as pd

def median_diff_ci(a: pd.Series, b: pd.Series, block=None,
                   n_boot=2000, seed=SEED):
    """Percentile interval for median(b) - median(a).

    block=None resamples points; block='7D' resamples contiguous
    weeks, keeping correlated neighbours together.
    """
    rng = np.random.default_rng(seed)
    def chunks(s):
        if block is None:
            return [np.array([v]) for v in s.dropna()]
        return [g.to_numpy() for _, g in
                s.dropna().groupby(pd.Grouper(freq=block)) if len(g)]
    ca, cb = chunks(a), chunks(b)
    diffs = [np.median(np.concatenate(
                 [cb[i] for i in rng.integers(0, len(cb), len(cb))]))
             - np.median(np.concatenate(
                 [ca[i] for i in rng.integers(0, len(ca), len(ca))]))
             for _ in range(n_boot)]
    lo, hi = np.quantile(diffs, [0.025, 0.975])
    return {"block": block or "naive", "lo": round(lo, 3),
            "hi": round(hi, 3), "width": round(hi - lo, 3)}

oxy = readings.query("sensor == 'oxygen'").set_index("ts_utc")
a = oxy.query("site_id == 'NO-NO'")["value"]
b = oxy.query("site_id == 'NO-VE'")["value"]
for blk in [None, "1D", "7D", "28D"]:
    print(median_diff_ci(a, b, block=blk))
