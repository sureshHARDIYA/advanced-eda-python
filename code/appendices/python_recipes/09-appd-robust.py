# Extracted from appendices/python-recipes.tex:142-154
# Label: lst:appD-robust
# Caption: Robust and classical summaries side by side

def robust_summary(s):
    """Both summaries, plus the sd-to-MAD ratio as a trust diagnostic."""
    s = s.dropna()
    med = s.median()
    mad = (s - med).abs().median()
    return pd.Series({
        "n": len(s), "mean": s.mean(), "median": med,
        "sd": s.std(), "mad_scaled": 1.4826 * mad,
        "sd_to_mad": s.std() / (1.4826 * mad) if mad else np.nan,
        "skew": s.skew(),
    })
