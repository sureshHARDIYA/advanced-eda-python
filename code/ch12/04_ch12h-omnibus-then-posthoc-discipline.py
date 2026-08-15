# Omnibus first, pairwise after, corrected always
# Chapter 12, listing lst:ch12h-omnibus-then-posthoc-discipline

from itertools import combinations

def groups_report(df, value: str, group: str, q=0.10) -> dict:
    """Kruskal-Wallis omnibus, then BH-corrected pairwise rank tests.

    The omnibus gate prevents the worst habit: running all pairs and
    reporting the smallest p-value as if it were one comparison.
    """
    parts = {g: s[value].dropna().to_numpy()
             for g, s in df.groupby(group, observed=True)
             if s[value].notna().sum() >= 30}
    kw = stats.kruskal(*parts.values())
    out = {"groups": len(parts), "kruskal_p": kw.pvalue, "pairs": None}
    if kw.pvalue >= 0.05:
        return out            # no licence to go pairwise

    rows = [{"pair": f"{g1} vs {g2}",
             "p": stats.mannwhitneyu(parts[g1], parts[g2]).pvalue}
            for g1, g2 in combinations(parts, 2)]
    pairs = pd.DataFrame(rows).sort_values("p")
    m = len(pairs)
    pairs["bh_threshold"] = q * np.arange(1, m + 1) / m
    passing = pairs["p"].to_numpy() <= pairs["bh_threshold"].to_numpy()
    cutoff = np.max(np.where(passing)[0]) + 1 if passing.any() else 0
    pairs["significant"] = np.arange(m) < cutoff
    out["pairs"] = pairs
    return out

report = groups_report(oxy, "value", "site_id")
