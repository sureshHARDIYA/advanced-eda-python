# Target encoding without and with self-contamination
# Appendix (exercise-solutions), listing lst:appE-target-encoding

import numpy as np
import pandas as pd
from sklearn.model_selection import KFold

def encode_naive(df, col="site_id", target="growth_pct"):
    # Each row's encoding includes that row's own target: the leak.
    return df[col].map(df.groupby(col, observed=True)[target].mean())

def encode_oof(df, col="site_id", target="growth_pct",
               n_splits=5, seed=SEED):
    """Each row is encoded using only the other folds, which is
    the information production will actually possess."""
    enc = pd.Series(np.nan, index=df.index)
    global_mean = df[target].mean()
    for tr, va in KFold(n_splits, shuffle=True,
                        random_state=seed).split(df):
        fold_means = (df.iloc[tr].groupby(col, observed=True)[target]
                        .mean())
        enc.iloc[va] = df.iloc[va][col].map(fold_means)
    return enc.fillna(global_mean)

pen_week["site_enc_naive"] = encode_naive(pen_week)
pen_week["site_enc_oof"] = encode_oof(pen_week)
# Fit the same model on each column and compare CV scores:
# the naive score will be better, and it is lying to you.
