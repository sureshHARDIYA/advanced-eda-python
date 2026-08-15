# A two-group report that checks itself
# Chapter 12, listing lst:ch12h-two-group-report-all-three-views

def two_group_report(a, b, paired=False) -> dict:
    """Welch t, rank test, and a robust effect size, side by side.

    When the three agree, report any of them. When they disagree, the
    disagreement is the finding: it means tails or outliers are
    driving the parametric result, and the data needs another look
    before any test is quoted.
    """
    a = pd.Series(a).dropna()
    b = pd.Series(b).dropna()

    if paired:
        if len(a) != len(b):
            raise ValueError("paired test needs aligned samples")
        t = stats.ttest_rel(a, b)
        r = stats.wilcoxon(a, b)
    else:
        t = stats.ttest_ind(a, b, equal_var=False)   # Welch
        r = stats.mannwhitneyu(a, b, alternative="two-sided")

    u_norm = (r.statistic / (len(a) * len(b))) if not paired else np.nan
    return {"n_a": len(a), "n_b": len(b),
            "welch_t_p": t.pvalue, "rank_p": r.pvalue,
            "prob_superiority": u_norm,
            "median_diff": b.median() - a.median(),
            "agree": (t.pvalue < 0.05) == (r.pvalue < 0.05)}

print(two_group_report(site_a, site_b))
