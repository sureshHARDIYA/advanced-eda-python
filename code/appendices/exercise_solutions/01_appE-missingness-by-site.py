# Null rate by site-month, screened against the median cell
# Appendix (exercise-solutions), listing lst:appE-missingness-by-site

import pandas as pd

def missingness_screen(readings: pd.DataFrame, factor: float = 3.0):
    """Null rate of value per site-month, flagged against the median.

    The median cell is the typical cell. A cell several times above
    it is not noise; it is hardware, integration, or process, and
    the shape of the excess usually says which.
    """
    df = readings.assign(month=readings["ts_utc"].dt.to_period("M"))
    cells = (df.groupby(["site_id", "month"], observed=True)["value"]
               .agg(n="size", nulls=lambda s: s.isna().sum()))
    cells["null_rate"] = cells["nulls"] / cells["n"]

    typical = cells["null_rate"].median()
    suspects = cells[cells["null_rate"] > factor * typical]
    return suspects.sort_values("null_rate", ascending=False), typical

suspects, typical = missingness_screen(readings)
print(f"typical cell: {typical:.4%}")
print(suspects)
