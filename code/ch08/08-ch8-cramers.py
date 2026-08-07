# Extracted from chapters/8/chapter8.tex:490-506
# Label: lst:ch8-cramers
# Caption: Cram\'er's V with a bias correction

def cramers_v(a, b, bias_correct=True):
    # Association between two categorical variables, on [0, 1].
    # The correction matters at high cardinality: uncorrected V drifts
    # upward with the number of categories, so two ID-like columns can
    # appear strongly associated when they are independent.
    tab = pd.crosstab(a, b)
    chi2 = stats.chi2_contingency(tab, correction=False)[0]
    n = tab.to_numpy().sum()
    r, k = tab.shape
    if not bias_correct:
        return np.sqrt(chi2 / (n * (min(r, k) - 1)))
    phi2 = max(0, chi2 / n - (k - 1) * (r - 1) / (n - 1))
    rc = r - (r - 1) ** 2 / (n - 1)
    kc = k - (k - 1) ** 2 / (n - 1)
    return np.sqrt(phi2 / max(min(kc - 1, rc - 1), 1e-12))
