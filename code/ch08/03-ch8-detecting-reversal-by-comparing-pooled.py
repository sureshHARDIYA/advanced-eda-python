# Extracted from chapters/8/chapter8.tex:201-232
# Label: lst:ch8-detecting-reversal-by-comparing-pooled
# Caption: Detecting reversal by comparing pooled and within-group slopes

import numpy as np

def simpson_check(df: pd.DataFrame, x: str, y: str,
                  by: str, min_n: int = 200) -> pd.DataFrame:
    """Compare the pooled slope against every within-group slope.

    A sign disagreement is Simpson's paradox and means the pooled
    number is describing between-group differences, not the
    relationship you asked about.
    """
    sub = df[[x, y, by]].dropna()
    pooled = np.polyfit(sub[x], sub[y], 1)[0]

    rows = []
    for key, g in sub.groupby(by, observed=True):
        if len(g) < min_n:
            continue
        slope = np.polyfit(g[x], g[y], 1)[0]
        rows.append({by: key, "n": len(g), "slope": slope})

    out = pd.DataFrame(rows)
    out["pooled_slope"] = pooled
    out["sign_disagrees"] = np.sign(out["slope"]) != np.sign(pooled)
    return out

check = simpson_check(readings_wide, x="feed_kg", y="growth_rate",
                      by="site_id")
print(f"pooled slope: {check['pooled_slope'].iloc[0]:.4f}")
print(f"sites disagreeing in sign: {check['sign_disagrees'].sum()} "
      f"of {len(check)}")
