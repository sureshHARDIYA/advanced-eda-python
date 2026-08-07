# Extracted from chapters/14/chapter14.tex:291-304
# Label: lst:ch13-dask-exploration-shuffle-warning
# Caption: Dask for exploration, with the shuffle warning

import dask.dataframe as dd

ddf = dd.read_parquet("data/processed/readings/**/*.parquet",
                      columns=["site_id", "sensor", "ts_utc", "value"])

# Cheap: embarrassingly parallel, one pass, no data movement.
per_partition = ddf.groupby("sensor")["value"].mean().compute()

# Expensive: requires a shuffle, because rows for one group live in
# many partitions. On a high-cardinality key this dominates runtime
# and is the usual reason a distributed job is slower than a laptop.
per_pen = ddf.groupby("pen_id")["value"].median().compute()
