# Extracted from chapters/11/chapter11.tex:462-471
# Label: lst:ch10-superiority
# Caption: Probability of superiority

def probability_of_superiority(a, b):
    # P(a random draw from A exceeds a random draw from B).
    # 0.5 means the groups are interchangeable. Distance from 0.5 is
    # the effect, on a scale that survives any monotone transformation.
    a = pd.Series(a).dropna().to_numpy()
    b = pd.Series(b).dropna().to_numpy()
    u = stats.mannwhitneyu(a, b, alternative="two-sided").statistic
    return {"A": u / (len(a) * len(b)), "n_a": len(a), "n_b": len(b)}
