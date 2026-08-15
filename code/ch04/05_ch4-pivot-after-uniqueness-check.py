# Pivoting only after checking uniqueness
# Chapter 4, listing lst:ch4-pivot-after-uniqueness-check

pivot_key = ["pen_id", "date", "sensor"]
dupes = readings.duplicated(pivot_key, keep=False)

if dupes.any():
    offenders = (readings.loc[dupes, pivot_key]
                 .value_counts()
                 .head(20))
    raise ValueError(
        "Cannot pivot: pen/date/sensor is not unique.\n"
        f"{offenders}"
    )

wide = readings.pivot(index=["pen_id", "date"],
                      columns="sensor",
                      values="value")
