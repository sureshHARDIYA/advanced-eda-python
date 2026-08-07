# Extracted from chapters/8/chapter8.tex:273-299
# Label: lst:ch8-stratified-association-does-relationship-survive
# Caption: Stratified association: does the relationship survive conditioning?

def stratified_association(df, x, y, by, bins=None, min_n=200):
    """Association within strata of a candidate confounder.

    If the association collapses inside every stratum, the confounder
    was producing it. If it survives roughly unchanged, that
    particular explanation is ruled out (others remain).
    """
    sub = df[[x, y, by]].dropna()
    if bins is not None:
        sub = sub.assign(**{by: pd.qcut(sub[by], bins, duplicates="drop")})

    overall = sub[x].corr(sub[y], method="spearman")
    rows = []
    for key, g in sub.groupby(by, observed=True):
        if len(g) < min_n:
            continue
        rows.append({"stratum": key, "n": len(g),
                     "spearman": g[x].corr(g[y], method="spearman")})
    out = pd.DataFrame(rows)
    out["overall"] = overall
    out["shrinkage"] = 1 - (out["spearman"].abs() / abs(overall))
    return out

print(stratified_association(readings_wide, "feed_kg", "growth_rate",
                             by="temp_c", bins=5))
