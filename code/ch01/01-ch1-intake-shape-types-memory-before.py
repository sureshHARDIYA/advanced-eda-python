# Extracted from chapters/1/chapter1.tex:429-444
# Label: lst:ch1-intake-shape-types-memory-before
# Caption: Intake: shape, types, and memory before anything else

import pandas as pd

# Read a bounded set of columns first. On an unfamiliar 40M-row table,
# loading everything is how you lose ten minutes and learn nothing you
# could not have learned from a narrow slice.
readings = pd.read_parquet(
    "data/raw/readings.parquet",
    columns=["site_id", "pen_id", "ts_utc", "sensor", "value",
             "quality_flag", "ingested_at"],
)

print(readings.shape)
print(readings.dtypes)
print(readings.memory_usage(deep=True).sum() / 1e9, "GB")
