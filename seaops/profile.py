"""A first-pass profile that earns its keep.

Chapter 1 argues that the default `.describe()` answers the wrong questions:
it reports central tendency for columns whose problem is missingness, and
says nothing about grain, cardinality, or how much of a column is a single
repeated value. This is the profile the book actually uses.

    from seaops.profile import profile
    profile(readings)
"""

from __future__ import annotations

import pandas as pd


def profile(df: pd.DataFrame, sample: int | None = 200_000) -> pd.DataFrame:
    """One row per column, ordered by how much trouble it is likely to cause.

    Reports the things that change what you do next: how much is missing, how
    much is one repeated value, how many distinct values there are relative to
    the row count, and -- for numerics -- a robust centre and spread rather
    than a mean that a sentinel can move.
    """
    frame = df.sample(sample, random_state=0) if (
        sample and len(df) > sample) else df
    n = len(frame)
    rows = []

    for col in frame.columns:
        s = frame[col]
        non_null = s.dropna()
        top_share = (non_null.value_counts(normalize=True).iloc[0]
                     if len(non_null) else float("nan"))
        row = {
            "column": col,
            "dtype": str(s.dtype),
            "null_pct": round(100 * s.isna().mean(), 3),
            "n_unique": int(non_null.nunique()),
            "unique_pct": round(100 * non_null.nunique() / n, 3) if n else 0.0,
            "top_value_pct": round(100 * top_share, 2),
            "constant": bool(non_null.nunique() <= 1),
        }
        if pd.api.types.is_numeric_dtype(s) and len(non_null):
            q1, med, q3 = non_null.quantile([0.25, 0.50, 0.75])
            row.update({
                "median": round(float(med), 4),
                "iqr": round(float(q3 - q1), 4),
                "min": round(float(non_null.min()), 4),
                "max": round(float(non_null.max()), 4),
            })
        rows.append(row)

    out = pd.DataFrame(rows)
    # Most missing first, then most degenerate: the order you want to read in.
    return out.sort_values(
        ["null_pct", "top_value_pct"], ascending=False
    ).reset_index(drop=True)


def grain_check(df: pd.DataFrame, grain: list[str]) -> pd.DataFrame:
    """Does `grain` actually identify a row? Returns the offending rows.

    Chapter 1's most expensive question. An empty result means the grain
    holds; anything else is the set of keys you believed were unique and
    were not.
    """
    counts = df.groupby(grain, observed=True).size()
    return counts[counts > 1].rename("rows").reset_index()
