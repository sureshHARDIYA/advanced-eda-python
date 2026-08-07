# Extracted from chapters/8/chapter8.tex:431-447
# Label: lst:ch8-partial
# Caption: Partial correlation, with the raw value for comparison

def partial_correlation(df, x, y, z, method="spearman"):
    # Association between x and y with the linear effect of z removed.
    # Reports both, so the shrinkage is visible. A large drop means z
    # explains the association; no drop rules z out as an explanation
    # without establishing anything causal.
    sub = df[[x, y, z]].dropna()
    rxy = sub[x].corr(sub[y], method=method)
    rxz = sub[x].corr(sub[z], method=method)
    ryz = sub[y].corr(sub[z], method=method)
    denom = np.sqrt((1 - rxz**2) * (1 - ryz**2))
    partial = (rxy - rxz * ryz) / denom if denom else np.nan
    return pd.Series({
        "n": len(sub), "raw": rxy, "partial": partial,
        "shrinkage": 1 - abs(partial) / abs(rxy) if rxy else np.nan,
    })
