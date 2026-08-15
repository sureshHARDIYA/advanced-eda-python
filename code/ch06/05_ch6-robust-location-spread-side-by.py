# Robust location and spread, side by side with the classical pair
# Chapter 6, listing lst:ch6-robust-location-spread-side-by

import numpy as np
import pandas as pd

def robust_summary(s: pd.Series) -> pd.Series:
    """Classical and robust summaries together, so the gap is visible.

    A large ratio between sd and scaled MAD is itself a finding: it
    says the tails or contamination are driving the classical spread.
    """
    s = s.dropna()
    med = s.median()
    mad = (s - med).abs().median()
    return pd.Series({
        "n": len(s),
        "mean": s.mean(),
        "median": med,
        "sd": s.std(),
        "mad_scaled": 1.4826 * mad,
        "iqr": s.quantile(0.75) - s.quantile(0.25),
        "sd_to_mad": s.std() / (1.4826 * mad) if mad else np.nan,
        "skew": s.skew(),
    })

print(readings.groupby("sensor", observed=True)["value"]
              .apply(robust_summary).unstack())
