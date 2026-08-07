# Extracted from chapters/17/chapter17.tex:78-101
# Label: lst:ch17-corrected-pipeline
# Caption: The corrected pipeline, reusing earlier chapters' functions

from seaops.clean import (normalise_feed_units, mask_sentinels,
                          dedupe_redelivery, to_utc)
from seaops.contracts import gate

feed = gate("data/raw/feed_events.parquet")      # Chapter 4
feed = to_utc(feed, "ts_local", "tz")            # Chapter 5, structural
feed = normalise_feed_units(feed)                # Chapter 5, units
readings = mask_sentinels(gate("data/raw/readings.parquet"))
readings = dedupe_redelivery(
    readings, key=["pen_id", "sensor", "sensor_serial", "ts_utc"],
    payload=["value"], order_by="ingested_at")

# Chapter 9: the last three days are incomplete. Exclude, do not trim
# silently, and record the cutoff so the report can state it.
CUTOFF = feed["ts_utc"].max() - pd.Timedelta("3D")
feed = feed[feed["ts_utc"] <= CUTOFF]

fcr = (joined.groupby("automated_feeding", observed=True)
             .apply(lambda g: g["feed_kg"].sum() / g["growth_kg"].sum()))
print(fcr)
# False    1.201
# True     1.147      -> 4.5%, less than half the claimed effect
