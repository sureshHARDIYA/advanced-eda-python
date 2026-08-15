# Decomposing the naive gap, one correction at a time
# Appendix (exercise-solutions), listing lst:appE-units-decomposition

import pandas as pd

def site_gap(feed: pd.DataFrame, col: str) -> float:
    """The headline number: gap between best and worst site."""
    m = feed.groupby("site_id", observed=True)[col].mean()
    return float(m.max() - m.min())

feed = feed_events.copy()

# Step 0: naive, pooling grams and kilograms as if they agreed.
gap_naive = site_gap(feed, "qty")

# Step 1: units correction only (cutover 2025-02-14, factor 1000).
pre = feed["ts_local"] < "2025-02-14"
feed["qty_kg"] = feed["qty"].where(~pre, feed["qty"] / 1000.0)
gap_units = site_gap(feed, "qty_kg")

# Step 2: full pipeline (dedup, late-arrival exclusion window).
feed_full = corrected_pipeline(feed)          # from the case study
gap_full = site_gap(feed_full, "qty_kg")

units_share = (gap_naive - gap_units) / (gap_naive - gap_full)
print(f"naive gap:      {gap_naive:,.1f}")
print(f"after units:    {gap_units:,.1f}")
print(f"fully corrected:{gap_full:,.1f}")
print(f"units correction accounts for {units_share:.0%} of the gap")
