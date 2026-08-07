# Extracted from chapters/15/chapter15.tex:73-103
# Label: lst:ch14-diffable-profile
# Caption: A diffable profile snapshot

import json
import pandas as pd

def profile_snapshot(df: pd.DataFrame, numeric_cols: list[str]) -> dict:
    """A compact, stable profile suitable for diffing between runs.

    Deliberately excludes anything that changes every run for
    uninteresting reasons: no timestamps of execution, no row-level
    detail, no ordering-dependent values. A diff should contain only
    real changes, or nobody will read it twice.
    """
    out = {"rows": int(len(df)), "columns": {}}
    for c in df.columns:
        s = df[c]
        col = {"dtype": str(s.dtype),
               "null_pct": round(100 * s.isna().mean(), 3),
               "n_unique": int(s.nunique(dropna=True))}
        if c in numeric_cols and pd.api.types.is_numeric_dtype(s):
            q = s.quantile([0.01, 0.25, 0.5, 0.75, 0.99])
            col |= {f"p{int(k*100):02d}": round(float(v), 4)
                    for k, v in q.items()}
            med = s.median()
            col["mad"] = round(float(1.4826 * (s - med).abs().median()), 4)
        out["columns"][c] = col
    return out

with open("findings/profile-latest.json", "w") as fh:
    json.dump(profile_snapshot(readings, ["value"]), fh,
              indent=2, sort_keys=True)
