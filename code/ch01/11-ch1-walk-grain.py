# Extracted from chapters/1/chapter1.tex:940-944
# Label: lst:ch1-walk-grain
# Caption: Step 3: test the hypothesised grain

candidate = ["pen_id", "sensor", "ts_utc"]
dupes = readings.duplicated(subset=candidate, keep=False)
print(f"violating rows: {dupes.sum():,}")
