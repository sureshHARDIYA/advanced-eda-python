# Expected pen-days from the lifecycle, not the cross product
# Appendix (exercise-solutions), listing lst:appE-completeness-lifecycle

import pandas as pd

def completeness(readings, pens):
    """Missing pen-days, expected only within each pen's active window.

    The cross product assumes every pen existed for the whole
    calendar. The pens table knows better, and using it is the
    difference between a defect count and an accusation."""
    observed = (readings.assign(date=readings["ts_utc"].dt.normalize())
                        [["pen_id", "date"]].drop_duplicates())

    active = pens.assign(
        date=lambda d: d.apply(lambda r: pd.date_range(
            r["commissioned"], r["decommissioned"], freq="D"), axis=1)
    ).explode("date")[["pen_id", "date"]]

    missing = active.merge(observed, on=["pen_id", "date"],
                           how="left", indicator=True)
    n_missing = (missing["_merge"] == "left_only").sum()

    span = pd.date_range(readings["ts_utc"].min().normalize(),
                         readings["ts_utc"].max().normalize(), freq="D")
    naive = len(pens) * len(span) - len(observed)
    return {"lifecycle_missing": int(n_missing), "naive_missing": int(naive),
            "ratio": naive / n_missing}

print(completeness(readings, pens))
