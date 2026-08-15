# Pooled slope against within-site slopes
# Appendix (exercise-solutions), listing lst:appE-simpson-check

import numpy as np
import pandas as pd

def simpson_check(pen_week: pd.DataFrame,
                  x="feed_kg", y="growth_pct", group="site_id"):
    """One pooled slope, one slope per site. If the pooled sign
    disagrees with the within-site consensus, the pooled number is
    answering a between-site question with a within-site voice."""
    def slope(df):
        if len(df) < 30:
            return np.nan
        return np.polyfit(df[x], df[y], 1)[0]

    pooled = slope(pen_week)
    within = (pen_week.groupby(group, observed=True)
                      .apply(slope).rename("slope"))
    return {"pooled_slope": round(pooled, 4),
            "within_median": round(within.median(), 4),
            "within_range": (round(within.min(), 4),
                             round(within.max(), 4)),
            "sign_flip": bool(np.sign(pooled) != np.sign(within.median()))}

print(simpson_check(pen_week))
