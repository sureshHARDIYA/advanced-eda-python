# Extracted from chapters/14/chapter14.tex:215-236
# Label: lst:ch13-lazy-pipeline-reads-only-what
# Caption: A lazy pipeline that reads only what it needs

import polars as pl

lazy = (
    pl.scan_parquet("data/processed/readings/**/*.parquet")   # no read yet
      .filter(pl.col("sensor") == "oxygen")
      .filter(~pl.col("value").is_in([-9999, -999]))
      .group_by(["site_id", pl.col("ts_utc").dt.truncate("1d")])
      .agg([
          pl.col("value").median().alias("median_oxygen"),
          pl.col("value").count().alias("n"),
      ])
      .sort("median_oxygen")
)

# Inspect the optimised plan BEFORE running it. This is the habit that
# separates people who use lazy engines from people who are surprised
# by them.
print(lazy.explain(optimized=True))

result = lazy.collect()
