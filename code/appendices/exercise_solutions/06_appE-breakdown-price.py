# Mean shift versus median shift under sentinel masking
# Appendix (exercise-solutions), listing lst:appE-breakdown-price

import numpy as np
import pandas as pd

def shift_under_masking(readings: pd.DataFrame) -> pd.DataFrame:
    """Price the sentinels: how far did each statistic move?

    The median's stability is not a bonus feature; it is the
    definition of a high breakdown point doing its job.
    """
    raw = readings.groupby("sensor", observed=True)["value"]
    masked_vals = readings["value"].mask(readings["value"] <= -9000)
    clean = masked_vals.groupby(readings["sensor"], observed=True)

    out = pd.DataFrame({
        "mean_raw": raw.mean(), "mean_clean": clean.mean(),
        "median_raw": raw.median(), "median_clean": clean.median(),
    })
    out["mean_shift"] = (out["mean_clean"] - out["mean_raw"]).abs()
    out["median_shift"] = (out["median_clean"] - out["median_raw"]).abs()
    out["ratio"] = out["mean_shift"] / out["median_shift"].replace(0, np.nan)
    return out.round(3)

print(shift_under_masking(readings))
