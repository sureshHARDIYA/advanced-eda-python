# Extracted from chapters/5/chapter5.tex:468-500
# Label: lst:ch5-correcting-units-explicit-dated-rule
# Caption: Correcting the units with an explicit, dated rule

CUTOVER = pd.Timestamp("2025-02-14")
OVERLAP_END = pd.Timestamp("2025-02-28")

def normalise_feed_units(df: pd.DataFrame) -> pd.DataFrame:
    """Convert everything to kilograms, flagging each decision.

    The overlap window cannot be resolved by date alone, because both
    units appear. We use magnitude: a single feeding event of more
    than 500 kg does not happen in this operation, so values above
    that threshold in the window are grams. This is a domain
    assumption and it is recorded as one.
    """
    out = df.copy()
    out["qty_kg"] = out["qty"].astype("float64")
    out["unit_source"] = "recorded_kg"

    pre = out["ts_local"] < CUTOVER
    out.loc[pre, "qty_kg"] = out.loc[pre, "qty"] / 1000.0
    out.loc[pre, "unit_source"] = "converted_from_g_by_date"

    window = (out["ts_local"] >= CUTOVER) & (out["ts_local"] <= OVERLAP_END)
    looks_like_grams = window & (out["qty"] > 500)
    out.loc[looks_like_grams, "qty_kg"] = out.loc[looks_like_grams, "qty"] / 1000.0
    out.loc[looks_like_grams, "unit_source"] = "converted_from_g_by_magnitude"

    log_cleaning("normalise_feed_units",
                 affected=int(pre.sum() + looks_like_grams.sum()),
                 total=len(out),
                 reason="contracts/feed_events.yaml: unit cutover 2025-02-14",
                 reversible=True)
    return out
