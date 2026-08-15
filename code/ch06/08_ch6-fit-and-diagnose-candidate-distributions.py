# Fitting candidate distributions, with the failure located
# Chapter 6, listing lst:ch6-fit-and-diagnose-candidate-distributions

def distribution_report(s: pd.Series) -> pd.DataFrame:
    """Fit normal, log-normal, and exponential; compare in the tails.

    The comparison uses quantiles, not a goodness-of-fit p-value,
    because at operational n every test rejects every distribution
    (Chapter 12 dwells on this). What you need is WHERE the fit
    fails: a model right in the bulk and wrong in the tail is usable
    for centres and dangerous for thresholds.
    """
    x = s.dropna().to_numpy()
    q = [0.05, 0.25, 0.50, 0.75, 0.95, 0.99]
    emp = np.quantile(x, q)

    cands = {"normal": stats.norm(*stats.norm.fit(x))}
    if (x > 0).all():
        cands["lognormal"] = stats.lognorm(*stats.lognorm.fit(x, floc=0))
        cands["exponential"] = stats.expon(*stats.expon.fit(x, floc=0))

    rows = [{"q": qq, "empirical": e,
             **{name: d.ppf(qq) for name, d in cands.items()}}
            for qq, e in zip(q, emp)]
    return pd.DataFrame(rows).round(3)

print(distribution_report(feed_events["qty_kg"]))
