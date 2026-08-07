# Extracted from chapters/9/chapter9.tex:497-518
# Label: lst:ch9-influence
# Caption: The honest fragility measure: refit without the worst point

def influence_report(x, y):
    # Cook's distance ranks candidates; the refit quantifies the damage.
    # That second number is what belongs in a write-up and it is
    # almost never computed.
    x = np.asarray(x, float); y = np.asarray(y, float)
    f = simple_ols(x, y)
    n, xbar, Sxx = f["n"], x.mean(), f["Sxx"]

    h = 1 / n + (x - xbar) ** 2 / Sxx           # leverage, p = 2
    r_std = f["resid"] / (f["sigma"] * np.sqrt(1 - h))
    cooks = r_std ** 2 / 2 * h / (1 - h)

    worst = int(np.argmax(cooks))
    keep = np.arange(n) != worst
    refit = simple_ols(x[keep], y[keep])

    return {"worst_index": worst, "cooks_max": cooks.max(),
            "leverage_max": h.max(), "leverage_threshold": 2 * 2 / n,
            "slope_full": f["b1"], "slope_without": refit["b1"],
            "pct_change": 100 * (refit["b1"] - f["b1"]) / f["b1"]}
