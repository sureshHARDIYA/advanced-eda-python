# Parametric test and its rank cousin, run together
# Appendix (python-recipes), listing lst:appD-test-pair

def test_pair(x, y):
    """Run Welch's t and Mann-Whitney together; a lone parametric
    p-value on skewed sensor data is the trap this avoids."""
    x = pd.Series(x).dropna(); y = pd.Series(y).dropna()
    t = stats.ttest_ind(x, y, equal_var=False)
    u = stats.mannwhitneyu(x, y, alternative="two-sided")
    return {"p_welch": t.pvalue, "p_mannwhitney": u.pvalue,
            "prob_superiority": u.statistic / (len(x) * len(y)),
            "agree": (t.pvalue < 0.05) == (u.pvalue < 0.05)}
