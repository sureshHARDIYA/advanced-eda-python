# Six p-values, two grains
# Appendix (exercise-solutions), listing lst:appE-two-grains

def compare_at(df, label):
    a = df.query("site_id == 'NO-TR'")["value"]
    b = df.query("site_id == 'NO-FI'")["value"]
    return {"grain": label, "n": len(a) + len(b),
            "welch_p": stats.ttest_ind(a, b, equal_var=False).pvalue,
            "rank_p": stats.mannwhitneyu(a, b).pvalue,
            "perm_p": permutation_test(a, b)["p"]}

pw = (oxy.assign(week=oxy["ts_utc"].dt.to_period("W"))
        .groupby(["site_id", "pen_id", "week"], observed=True)["value"]
        .median().reset_index())
print(pd.DataFrame([compare_at(pw, "pen-week"),
                    compare_at(oxy, "raw 10-minute")]))
