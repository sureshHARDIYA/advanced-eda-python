# Extracted from chapters/18/chapter18.tex:145-166
# Label: lst:ch18-duckdb-profile
# Caption: DuckDB profile over raw readings

import duckdb

PROFILE_SQL = """
SELECT
    site_id,
    sensor,
    count(*) AS rows,
    min(ts_utc) AS first_ts,
    max(ts_utc) AS last_ts,
    avg(value IS NULL)::DOUBLE AS null_rate,
    avg(value = -9999)::DOUBLE AS sentinel_rate,
    approx_quantile(value, 0.50) AS median_value,
    approx_quantile(value, 0.99) AS p99_value
FROM read_parquet('data/raw/readings.parquet')
GROUP BY site_id, sensor
ORDER BY sensor, sentinel_rate DESC, site_id
"""

profile = duckdb.sql(PROFILE_SQL).df()
profile.to_parquet("reports/ch18/02_profile_summary.parquet")
