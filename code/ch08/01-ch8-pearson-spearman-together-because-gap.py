# Extracted from chapters/8/chapter8.tex:79-97
# Label: lst:ch8-pearson-spearman-together-because-gap
# Caption: Pearson and Spearman together, because the gap is the signal

import pandas as pd

def association(df: pd.DataFrame, a: str, b: str) -> pd.Series:
    """Both coefficients plus the diagnostic difference.

    |pearson| much below |spearman| means a monotone but nonlinear
    relationship. |pearson| much above means a few extreme points are
    carrying the linear fit. Either way the scatter plot is mandatory.
    """
    sub = df[[a, b]].dropna()
    p = sub[a].corr(sub[b], method="pearson")
    s = sub[a].corr(sub[b], method="spearman")
    return pd.Series({
        "n": len(sub), "pearson": p, "spearman": s, "gap": s - p,
    })

print(association(readings_wide, "temp_c", "oxygen"))
