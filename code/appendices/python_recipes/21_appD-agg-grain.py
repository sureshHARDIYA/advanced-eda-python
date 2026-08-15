# Aggregate and assert the output grain
# Appendix (python-recipes), listing lst:appD-agg-grain

def agg_to_grain(df, key, value="value"):
    """Aggregate and ASSERT the result is one row per key; a
    groupby that silently lands on the wrong grain poisons
    every downstream merge."""
    out = (df.groupby(key, observed=True)
             .agg(value_median=pd.NamedAgg(value, "median"),
                  _n=pd.NamedAgg(value, "size"))
             .reset_index())
    if out.duplicated(subset=key).any():
        raise AssertionError(f"output not unique on {key}")
    return out

# agg_to_grain(readings, key=["site_id", "pen_id", "sensor"])
