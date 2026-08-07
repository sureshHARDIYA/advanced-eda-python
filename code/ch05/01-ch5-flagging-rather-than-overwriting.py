# Extracted from chapters/5/chapter5.tex:57-80
# Label: lst:ch5-flagging-rather-than-overwriting
# Caption: Flagging rather than overwriting

import pandas as pd

SENTINELS = [-9999, -999]

def mask_sentinels(df: pd.DataFrame, col: str = "value") -> pd.DataFrame:
    """Convert sentinels to NA while recording that it happened.

    The original value is preserved in a shadow column. This costs
    memory and buys the ability to answer 'was this NA measured or
    manufactured?', which is otherwise unanswerable after the fact.
    """
    out = df.copy()
    hit = out[col].isin(SENTINELS)

    out[f"{col}_raw"] = out[col].where(hit)      # only where changed
    out[f"{col}_flag"] = hit.map({True: "sentinel", False: ""})
    out[col] = out[col].mask(hit)

    print(f"masked {hit.sum():,} sentinel values ({100*hit.mean():.2f}%)")
    return out

readings = mask_sentinels(readings)
