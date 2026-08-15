# Both intervals, computed side by side
# Appendix (exercise-solutions), listing lst:appE-two-intervals

import numpy as np
from scipy import stats

fit = simple_ols(weekly["feed_kg"], weekly["growth_gpd"])
b0, b1, sig = fit["b0"], fit["b1"], fit["sigma"]
n, Sxx, xbar = fit["n"], fit["Sxx"], weekly["feed_kg"].mean()
t = stats.t.ppf(0.975, n - 2)

rows = []
for x0 in [80, 120, 160]:                     # kg/week
    yhat = b0 + b1 * x0
    lever = 1 / n + (x0 - xbar) ** 2 / Sxx
    ci = t * sig * np.sqrt(lever)             # mean response
    pi = t * sig * np.sqrt(1 + lever)         # new observation
    rows.append({"feed": x0, "fit": round(yhat, 1),
                 "ci": f"+/-{ci:.1f}", "pi": f"+/-{pi:.1f}"})
print(pd.DataFrame(rows))
