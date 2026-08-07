# Extracted from appendices/python-recipes.tex:45-60
# Label: lst:appD-profile
# Caption: Column profile focused on decisions

def profile(df, sentinels=(-9999, -999, 9999)):
    """One row per column, carrying only facts that change decisions."""
    rows, n = [], len(df)
    for col in df.columns:
        s = df[col]
        row = {"column": col, "dtype": str(s.dtype),
               "null_pct": round(100 * s.isna().mean(), 2),
               "unique_pct": round(100 * s.nunique(dropna=True) / max(n, 1), 2)}
        if pd.api.types.is_numeric_dtype(s):
            row |= {"min": s.min(), "median": s.median(), "max": s.max(),
                    "sentinel_pct": round(100 * s.isin(sentinels).mean(), 2),
                    "zero_pct": round(100 * s.eq(0).mean(), 2)}
        rows.append(row)
    return pd.DataFrame(rows).set_index("column")
