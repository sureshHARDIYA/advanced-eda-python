# Cutting memory by encoding what the data actually is
# Chapter 2, listing lst:ch2-cutting-memory-by-encoding-what

import pandas as pd

before = readings.memory_usage(deep=True).sum() / 1e9

readings = readings.astype({
    "site_id": "category",      # 60 distinct values, not 40M strings
    "sensor": "category",       # 3 distinct values
    "pen_id": "int32",          # max ~800; int64 is 4x more than needed
    "value": "float32",         # sensors report 2 decimal places
    "quality_flag": "category",
})

after = readings.memory_usage(deep=True).sum() / 1e9
print(f"{before:.2f} GB -> {after:.2f} GB ({before/after:.1f}x smaller)")
