# Extracted from chapters/1/chapter1.tex:723-754
# Label: lst:ch1-compact-column-profile-focused-decisions
# Caption: A compact column profile focused on decisions

import pandas as pd

def profile(df: pd.DataFrame, sentinels=(-9999, -999, 9999)) -> pd.DataFrame:
    """One row per column, carrying the facts that change decisions.

    Deliberately small: a table you will read in full beats an
    exhaustive report you will skim.
    """
    rows, n = [], len(df)
    for col in df.columns:
        s = df[col]
        row = {
            "column": col,
            "dtype": str(s.dtype),
            "null_pct": round(100 * s.isna().sum() / n, 2),
            "n_unique": s.nunique(dropna=True),
            "unique_pct": round(100 * s.nunique(dropna=True) / max(n, 1), 2),
        }
        if pd.api.types.is_numeric_dtype(s):
            row["min"] = s.min()
            row["median"] = s.median()
            row["max"] = s.max()
            # Sentinels masquerade as data. Count them explicitly.
            row["sentinel_pct"] = round(100 * s.isin(sentinels).sum() / n, 2)
            # Exact zeros in a measurement column are often failed defaults.
            row["zero_pct"] = round(100 * s.eq(0).sum() / n, 2)
        rows.append(row)
    return pd.DataFrame(rows).set_index("column")

print(profile(readings))
