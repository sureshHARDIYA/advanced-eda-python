# Extracted from chapters/1/chapter1.tex:522-535
# Label: lst:ch1-testing-grain-hypothesis-rather-than
# Caption: Testing a grain hypothesis rather than assuming it

# Hypothesis: one row per (pen, sensor, timestamp).
candidate_key = ["pen_id", "sensor", "ts_utc"]

dupes = readings.duplicated(subset=candidate_key, keep=False)
print(f"rows violating hypothesised grain: {dupes.sum():,}")

if dupes.any():
    print(
        readings.loc[dupes]
        .sort_values(candidate_key + ["ingested_at"])
        .head(10)
    )
