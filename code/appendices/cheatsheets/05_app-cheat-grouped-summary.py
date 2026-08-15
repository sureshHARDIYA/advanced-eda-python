# Grouped summary pattern
# Appendix (eda-cheatsheets), listing lst:app-cheat-grouped-summary

summary = (
    df.groupby(["segment", "period"], observed=True)
      .agg(
          rows=("id", "size"),
          entities=("entity_id", "nunique"),
          median_value=("value", "median"),
          p95_value=("value", lambda s: s.quantile(0.95)),
          missing_pct=("value", lambda s: 100 * s.isna().mean()),
      )
      .reset_index()
)
