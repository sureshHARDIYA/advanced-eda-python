# Safe merge pattern for EDA
# Appendix (eda-cheatsheets), listing lst:app-cheat-safe-merge

before = len(events)
merged = events.merge(
    sites[["site_id", "region", "commissioned_at"]],
    on="site_id",
    how="left",
    validate="many_to_one",
    indicator=True,
)

assert len(merged) == before
assert (merged["_merge"] == "both").all()
merged = merged.drop(columns="_merge")
