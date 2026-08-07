# Extracted from appendices/python-recipes.tex:193-201
# Label: lst:appD-outliers
# Caption: Robust outlier flags

def robust_outliers(s, threshold=3.5):
    """Modified z-score. Immune to the masking that defeats z-scores."""
    med = s.median()
    mad = (s - med).abs().median()
    if mad == 0:
        return pd.Series(False, index=s.index)
    return (0.6745 * (s - med) / mad).abs() > threshold
