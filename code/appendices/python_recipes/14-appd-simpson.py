# Extracted from appendices/python-recipes.tex:205-219
# Label: lst:appD-simpson
# Caption: Simpson check

def simpson_check(df, x, y, by, min_n=200):
    """Compare the pooled slope against every within-group slope."""
    sub = df[[x, y, by]].dropna()
    pooled = np.polyfit(sub[x], sub[y], 1)[0]
    rows = []
    for key, g in sub.groupby(by, observed=True):
        if len(g) >= min_n:
            rows.append({by: key, "n": len(g),
                         "slope": np.polyfit(g[x], g[y], 1)[0]})
    out = pd.DataFrame(rows)
    out["pooled_slope"] = pooled
    out["sign_disagrees"] = np.sign(out["slope"]) != np.sign(pooled)
    return out
