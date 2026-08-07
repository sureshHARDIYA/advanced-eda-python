# Extracted from appendices/python-recipes.tex:159-164
# Label: lst:appD-ecdf
# Caption: Empirical CDF

def ecdf(s):
    """No bandwidth, no bins, no density invented outside the support."""
    x = np.sort(s.dropna().to_numpy())
    return x, np.arange(1, len(x) + 1) / len(x)
