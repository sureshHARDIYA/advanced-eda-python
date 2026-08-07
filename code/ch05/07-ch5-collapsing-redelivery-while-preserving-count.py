# Extracted from chapters/5/chapter5.tex:390-417
# Label: lst:ch5-collapsing-redelivery-while-preserving-count
# Caption: Collapsing redelivery while preserving the count

def dedupe_redelivery(df: pd.DataFrame, key: list[str],
                      payload: list[str], order_by: str) -> pd.DataFrame:
    """Collapse rows identical in payload, keeping the earliest.

    Refuses to run if any key group has differing payloads: that is a
    key-too-coarse problem, not redelivery, and collapsing it would
    silently discard real measurements.
    """
    varies = (df.groupby(key, observed=True)[payload]
                .nunique(dropna=False).gt(1).any(axis=1))
    if varies.any():
        raise ValueError(
            f"{varies.sum():,} key groups have differing payloads. "
            "These are not redelivery. Fix the grain before deduping."
        )

    before = len(df)
    out = (df.sort_values(order_by)
             .drop_duplicates(subset=key, keep="first")
             .assign(dedupe_removed=lambda d: 0))
    removed = before - len(out)

    log_cleaning("dedupe_redelivery", removed, before,
                 reason="at-least-once delivery; identical payloads",
                 reversible=False)
    return out
