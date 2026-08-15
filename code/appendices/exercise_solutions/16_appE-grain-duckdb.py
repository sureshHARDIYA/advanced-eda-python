# One grain check, two engines
# Appendix (exercise-solutions), listing lst:appE-grain-duckdb

import time
import duckdb
import pandas as pd

KEY = ["pen_id", "sensor", "sensor_serial", "ts_utc"]

t0 = time.perf_counter()
sql_count = duckdb.sql(f"""
    SELECT COALESCE(SUM(n - 1), 0) AS violations
    FROM (SELECT COUNT(*) AS n
          FROM 'data/readings.parquet'
          GROUP BY {', '.join(KEY)}
          HAVING COUNT(*) > 1)
""").fetchone()[0]
t_sql = time.perf_counter() - t0

t0 = time.perf_counter()
readings = pd.read_parquet("data/readings.parquet")
pd_count = int(readings.duplicated(subset=KEY).sum())
t_pd = time.perf_counter() - t0

assert sql_count == pd_count, "the engines disagree: investigate"
print(f"violations: {sql_count}  duckdb: {t_sql:.1f}s  pandas: {t_pd:.1f}s")
