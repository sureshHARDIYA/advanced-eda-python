# Extracted from appendices/eda-cheatsheets.tex:169-181
# Label: lst:app-cheat-robust-profile
# Caption: Robust numeric profile

def robust_profile(s: pd.Series) -> pd.Series:
    q = s.quantile([0.01, 0.25, 0.50, 0.75, 0.99])
    return pd.Series({
        "n": s.notna().sum(),
        "missing_pct": 100 * s.isna().mean(),
        "mean": s.mean(),
        "median": q.loc[0.50],
        "iqr": q.loc[0.75] - q.loc[0.25],
        "p01": q.loc[0.01],
        "p99": q.loc[0.99],
    })
