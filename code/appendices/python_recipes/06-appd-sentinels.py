# Extracted from appendices/python-recipes.tex:99-109
# Label: lst:appD-sentinels
# Caption: Mask sentinels while preserving the original

def mask_sentinels(df, col="value", sentinels=(-9999, -999)):
    """Convert sentinels to NA, keeping the original in a shadow column."""
    out = df.copy()
    hit = out[col].isin(sentinels)
    out[f"{col}_raw"] = out[col].where(hit)
    out[f"{col}_flag"] = hit.map({True: "sentinel", False: ""})
    out[col] = out[col].mask(hit)
    print(f"masked {hit.sum():,} ({100 * hit.mean():.2f}%)")
    return out
