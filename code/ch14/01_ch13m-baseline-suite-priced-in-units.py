# A baseline suite, priced in the units of the decision
# Chapter 14, listing lst:ch13m-baseline-suite-priced-in-units

import numpy as np
import pandas as pd

def baseline_suite(df, target: str, group: str, ts: str) -> pd.DataFrame:
    """Score the trivial predictors every model must beat.

    Errors are reported in the target's own units (MAE), because
    'we improved RMSE by 0.04' means nothing in a meeting and
    'we predict growth within 21 g/day, the naive guess is 34'
    means everything.
    """
    df = df.sort_values(ts)
    y = df[target]
    preds = {
        "global_median": pd.Series(y.median(), index=df.index),
        "group_median": df.groupby(group)[target].transform("median"),
        "persistence": df.groupby(group)[target].shift(1),
        "seasonal_naive": df.groupby(group)[target].shift(7),
    }
    rows = [{"baseline": name,
             "mae": (y - p).abs().mean(),
             "coverage": p.notna().mean()}
            for name, p in preds.items()]
    return pd.DataFrame(rows).sort_values("mae")

print(baseline_suite(pen_day, "growth_gpd", group="pen_id", ts="date"))
