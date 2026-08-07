# Extracted from chapters/13/chapter13.tex:242-261
# Label: lst:ch12-screening-text-post-hoc-contamination
# Caption: Screening text for post-hoc contamination

def leakage_terms(df, text_col: str, target: str, top: int = 20):
    """Tokens whose presence most shifts the target rate.

    A token that nearly determines the target is either a superb
    predictor or, far more often, written into the record BECAUSE the
    outcome occurred. The distinction is temporal, not statistical:
    check when the field was last written.
    """
    x = df[[text_col, target]].dropna()
    tokens = (x[text_col].str.lower().str.findall(r"[a-zA-Z]{3,}")
               .explode().rename("token"))
    joined = pd.concat([tokens, x[target].reindex(tokens.index)], axis=1)

    base = x[target].mean()
    stats = joined.groupby("token")[target].agg(["mean", "size"])
    stats = stats[stats["size"] >= 30]
    stats["lift"] = stats["mean"] / base
    return stats.sort_values("lift", ascending=False).head(top)
