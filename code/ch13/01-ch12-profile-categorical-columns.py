# Extracted from chapters/13/chapter13.tex:57-86
# Label: lst:ch12-profile-categorical-columns
# Caption: A profile for categorical columns

import numpy as np
import pandas as pd

def categorical_profile(s: pd.Series, top: int = 5) -> pd.Series:
    """Cardinality, concentration, entropy, and rare-level mass.

    The four numbers that decide how to encode a categorical variable
    and whether it is safe to use at all.
    """
    counts = s.value_counts(dropna=True)
    p = counts / counts.sum()
    k = len(counts)
    entropy = float(-(p * np.log2(p)).sum())

    return pd.Series({
        "n": int(s.notna().sum()),
        "cardinality": k,
        "pct_null": round(100 * s.isna().mean(), 2),
        "top1_share_pct": round(100 * p.iloc[0], 2) if k else np.nan,
        "top5_share_pct": round(100 * p.head(top).sum(), 2) if k else np.nan,
        "entropy_bits": round(entropy, 3),
        "entropy_norm": round(entropy / np.log2(k), 3) if k > 1 else 0.0,
        # Levels seen once are the ones that will not appear in production.
        "singleton_levels": int((counts == 1).sum()),
        "singleton_row_pct": round(100 * (counts == 1).sum() / counts.sum(), 3),
    })

print(feed_events["operator_id"].pipe(categorical_profile))
