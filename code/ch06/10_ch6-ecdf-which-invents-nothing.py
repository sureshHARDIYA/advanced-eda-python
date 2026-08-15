# The ECDF, which invents nothing
# Chapter 6, listing lst:ch6-ecdf-which-invents-nothing

import matplotlib.pyplot as plt

def ecdf(s: pd.Series):
    """Empirical CDF: no bandwidth, no bins, no invented density."""
    x = np.sort(s.dropna().to_numpy())
    y = np.arange(1, len(x) + 1) / len(x)
    return x, y

fig, ax = plt.subplots(figsize=(7, 4))
for sensor, grp in readings.groupby("sensor", observed=True):
    x, y = ecdf(grp["value"])
    ax.step(x, y, where="post", label=sensor)
ax.set_xlabel("reading")
ax.set_ylabel("cumulative proportion")
ax.legend()
