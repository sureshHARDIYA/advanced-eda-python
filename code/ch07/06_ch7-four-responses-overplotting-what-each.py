# Four responses to overplotting, with what each costs
# Chapter 7, listing lst:ch7-four-responses-overplotting-what-each

fig, axes = plt.subplots(2, 2, figsize=(11, 8))
sub = readings.query("sensor == 'oxygen'").dropna(subset=["value"])

# 1. Transparency: honest, but saturates and hides density above ~5% alpha.
axes[0, 0].scatter(sub["temp_c"], sub["value"], s=2, alpha=0.02,
                   color="#31688e", linewidths=0)
axes[0, 0].set_title("alpha (hides density once saturated)")

# 2. Hexbin: shows density truthfully; loses individual outliers, which
#    is precisely what Chapter 10 will care about.
hb = axes[0, 1].hexbin(sub["temp_c"], sub["value"], gridsize=60,
                       cmap="viridis", mincnt=1)
axes[0, 1].set_title("hexbin (loses individual points)")

# 3. Sample: keeps outlier visibility proportionally, loses rare events.
s = sub.sample(20_000, random_state=SEED)
axes[1, 0].scatter(s["temp_c"], s["value"], s=4, alpha=0.3,
                   color="#31688e", linewidths=0)
axes[1, 0].set_title("sample n=20k (rare events may vanish)")

# 4. Density contours plus outliers plotted individually: the compromise
#    I use most, because it shows both the mass and the exceptions.
axes[1, 1].hexbin(sub["temp_c"], sub["value"], gridsize=60,
                  cmap="Greys", mincnt=1)
tail = sub[sub["value"] > sub["value"].quantile(0.999)]
axes[1, 1].scatter(tail["temp_c"], tail["value"], s=8, color="#d1495b")
axes[1, 1].set_title("density + explicit tail")
plt.tight_layout()
