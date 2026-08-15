# Predicted versus actual memory for readings
# Appendix (exercise-solutions), listing lst:appE-memory-estimate

import pandas as pd

N_ROWS = 40_000_000          # from the extract manifest, not a guess

def predict_mb(n, str_cols, num_cols, avg_len=8):
    """Schema arithmetic. A Python str of length 8 costs ~57 bytes
    as an object; as a category it costs ~1-4 bytes per row plus
    the dictionary. That single fact is most of the gap."""
    obj = n * str_cols * (49 + avg_len)          # object dtype
    cat = n * str_cols * 4                       # categorical codes
    num = n * num_cols * 8                       # float64 / datetime64
    return {"as_object_mb": (obj + num) / 1e6,
            "as_category_mb": (cat + num) / 1e6}

print(predict_mb(N_ROWS, str_cols=3, num_cols=2))

readings = pd.read_parquet("data/readings.parquet")
actual = readings.memory_usage(deep=True).sum() / 1e6
print(f"actual: {actual:,.0f} MB")
print(readings.dtypes)       # the dtypes explain which prediction won
