# Extracted from chapters/1/chapter1.tex:801-813
# Label: lst:ch1-missingness-by-segment-where-signal
# Caption: Missingness by segment, where the signal usually is

# Aggregate missingness hides the pattern. Segment by the dimension most
# likely to correspond to a different upstream system.
by_site = (
    readings.assign(is_null=readings["value"].isna())
    .groupby("site_id", observed=True)["is_null"]
    .agg(["mean", "size"])
    .rename(columns={"mean": "null_rate", "size": "rows"})
    .sort_values("null_rate", ascending=False)
)

print(by_site.head(10))
