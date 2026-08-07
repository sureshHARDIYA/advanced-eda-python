# Extracted from chapters/8/chapter8.tex:119-158
# Label: lst:ch8-screen-reports-nonlinearity-rather-than
# Caption: A screen that reports nonlinearity rather than hiding it

import numpy as np
from itertools import combinations

def relationship_screen(df: pd.DataFrame, cols: list[str],
                        min_n: int = 500) -> pd.DataFrame:
    """Rank pairs by association, flagging nonlinearity and fragility.

    Reports three things a correlation matrix cannot: whether the
    relationship is nonlinear (spearman >> pearson), whether it is
    driven by a handful of points (pearson collapses when the extreme
    1% is removed), and how many observations support it.
    """
    rows = []
    for a, b in combinations(cols, 2):
        sub = df[[a, b]].dropna()
        if len(sub) < min_n:
            continue
        p = sub[a].corr(sub[b])
        s = sub[a].corr(sub[b], method="spearman")

        # Refit without the most extreme 1% of each variable.
        lo, hi = sub[a].quantile([0.005, 0.995])
        lo2, hi2 = sub[b].quantile([0.005, 0.995])
        trimmed = sub[(sub[a].between(lo, hi)) & (sub[b].between(lo2, hi2))]
        p_trim = trimmed[a].corr(trimmed[b])

        rows.append({
            "a": a, "b": b, "n": len(sub),
            "pearson": p, "spearman": s,
            "nonlinear": s - p,
            "fragility": p - p_trim,
        })
    return (pd.DataFrame(rows)
              .assign(strength=lambda d: d["spearman"].abs())
              .sort_values("strength", ascending=False))

print(relationship_screen(readings_wide,
                          ["temp_c", "oxygen", "salinity", "feed_kg"]))
