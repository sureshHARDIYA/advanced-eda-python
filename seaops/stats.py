"""Effect sizes and intervals that respect dependence.

Chapter 11's position in code: a point estimate without an interval is a
decision waiting to be made badly, and an interval computed as though
correlated observations were independent is worse than none, because it
looks rigorous while being too narrow.

    from seaops.stats import effect_size, block_bootstrap_ci
"""

from __future__ import annotations

import numpy as np
import pandas as pd

RNG = np.random.default_rng(20260301)


def effect_size(baseline, treatment) -> pd.Series:
    """Absolute, relative, and robust standardised difference.

    Three numbers because they fail differently. The absolute difference is
    what the business pays for; the relative one is what gets quoted; the
    robust d -- median difference over a MAD-based spread -- is the one that
    does not move when a handful of outliers do.
    """
    a = pd.Series(baseline).dropna()
    b = pd.Series(treatment).dropna()

    absolute = float(b.median() - a.median())
    relative = 100 * absolute / abs(a.median()) if a.median() else np.nan

    # Median absolute deviation, scaled to be comparable with a normal SD.
    def mad(s):
        return 1.4826 * float((s - s.median()).abs().median())

    pooled = np.sqrt((mad(a) ** 2 + mad(b) ** 2) / 2)
    robust_d = absolute / pooled if pooled else np.nan

    return pd.Series({
        "n_baseline": len(a), "n_treatment": len(b),
        "absolute_diff": round(absolute, 4),
        "relative_diff_pct": round(relative, 2),
        "robust_d": round(robust_d, 3),
    })


def block_bootstrap_ci(series, block="14D", n_boot: int = 2000,
                       alpha: float = 0.05, statistic=np.mean) -> pd.Series:
    """Bootstrap interval that resamples contiguous blocks, not rows.

    Serially correlated observations carry less information than their count
    suggests. Resampling individual rows ignores that and produces an interval
    that is far too narrow. Resampling contiguous blocks preserves the local
    dependence structure, so the interval widens to something honest.

    `block` may be a pandas offset alias when the series has a DatetimeIndex,
    or an integer number of observations otherwise.
    """
    s = pd.Series(series).dropna()
    if len(s) < 2:
        raise ValueError("need at least two observations")

    if isinstance(s.index, pd.DatetimeIndex) and isinstance(block, str):
        span = s.index.max() - s.index.min()
        n_blocks = max(int(span / pd.Timedelta(block)), 1)
        block_len = max(len(s) // n_blocks, 1)
    elif isinstance(block, str):
        # No time index: fall back to a block length that keeps ~20 blocks,
        # which is the usual rule of thumb for this estimator.
        block_len = max(len(s) // 20, 1)
    else:
        block_len = max(int(block), 1)

    values = s.to_numpy()
    n_draw = int(np.ceil(len(values) / block_len))
    starts_hi = max(len(values) - block_len, 0) + 1

    estimates = np.empty(n_boot)
    for i in range(n_boot):
        starts = RNG.integers(0, starts_hi, n_draw)
        sample = np.concatenate([values[j:j + block_len] for j in starts])
        estimates[i] = statistic(sample[:len(values)])

    lo, hi = np.quantile(estimates, [alpha / 2, 1 - alpha / 2])
    return pd.Series({
        "estimate": round(float(statistic(values)), 4),
        "lo": round(float(lo), 4),
        "hi": round(float(hi), 4),
        "block_len": block_len,
        "includes_zero": bool(lo <= 0 <= hi),
    })
