# Extracted from chapters/8/chapter8.tex:332-354
# Label: lst:ch8-interaction-as-slope-variation-across
# Caption: Interaction as slope variation across strata

def interaction_scan(df, x, y, z, bins=4, min_n=200):
    """Fit the x-y slope within each stratum of z.

    Substantial variation in the slope means reporting one number for
    the x-y relationship is a category error: the relationship is
    different for different values of z, and that IS the finding.
    """
    sub = df[[x, y, z]].dropna()
    sub = sub.assign(_stratum=pd.qcut(sub[z], bins, duplicates="drop"))
    rows = []
    for key, g in sub.groupby("_stratum", observed=True):
        if len(g) < min_n:
            continue
        slope, intercept = np.polyfit(g[x], g[y], 1)
        rows.append({"stratum": str(key), "n": len(g), "slope": slope})
    out = pd.DataFrame(rows)
    out["slope_range"] = out["slope"].max() - out["slope"].min()
    return out

print(interaction_scan(readings_wide, x="feed_kg", y="growth_rate",
                       z="temp_c"))
