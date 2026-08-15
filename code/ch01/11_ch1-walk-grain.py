# Step 3: test the hypothesised grain
# Chapter 1, listing lst:ch1-walk-grain

candidate = ["pen_id", "sensor", "ts_utc"]
dupes = readings.duplicated(subset=candidate, keep=False)
print(f"violating rows: {dupes.sum():,}")
