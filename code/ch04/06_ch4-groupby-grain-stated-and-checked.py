# An aggregation that states and checks its output grain
# Chapter 4, listing lst:ch4-groupby-grain-stated-and-checked

def aggregate_to(df, grain: list[str], spec: dict) -> pd.DataFrame:
    """Aggregate and assert the result's grain in one motion.

    `spec` maps output column -> (input column, aggfunc). Naming the
    aggregation into the column ('oxygen_median', not 'oxygen') means
    nobody downstream mistakes a summary for a reading.
    """
    out = (df.groupby(grain, observed=True, dropna=False)
             .agg(**{name: pd.NamedAgg(col, fn)
                     for name, (col, fn) in spec.items()})
             .reset_index())
    dup = out.duplicated(grain).sum()
    if dup:
        raise AssertionError(f"aggregation broke its own grain: {dup} dupes")
    return out

pen_day = aggregate_to(
    readings.query("sensor == 'oxygen'"),
    grain=["pen_id", "date"],
    spec={"oxygen_median": ("value", "median"),
          "oxygen_n": ("value", "size")},
)
