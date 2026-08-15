# A normality panel that respects sample size
# Chapter 12, listing lst:ch12h-normality-panel-with-interpretation

def normality_panel(s: pd.Series, alpha=0.05) -> dict:
    """Shapiro-Wilk, Anderson-Darling, and D'Agostino K2, with advice.

    At n > 5000 these tests reject for departures far too small to
    change any decision, so the panel reports skew and excess kurtosis
    as the actionable numbers and treats the p-values as commentary.
    """
    x = pd.Series(s).dropna().to_numpy()
    n = len(x)

    sw = stats.shapiro(x[:5000])          # documented n limit
    ad = stats.anderson(x, dist="norm")
    k2 = stats.normaltest(x)              # D'Agostino-Pearson

    skew, kurt = stats.skew(x), stats.kurtosis(x)
    verdict = ("visual check only: at this n the tests detect "
               "irrelevant departures") if n > 5000 else (
               "compatible with normal" if k2.pvalue > alpha
               else "departs from normal")

    return {"n": n, "skew": round(skew, 2),
            "excess_kurtosis": round(kurt, 2),
            "shapiro_p": sw.pvalue, "dagostino_p": k2.pvalue,
            "anderson_stat": ad.statistic,
            "anderson_crit_5pct": ad.critical_values[2],
            "verdict": verdict}

print(normality_panel(oxy.query("site_id == 'S01'")["value"]))
