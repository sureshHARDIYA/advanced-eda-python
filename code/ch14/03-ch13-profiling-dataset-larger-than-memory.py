# Extracted from chapters/14/chapter14.tex:140-163
# Label: lst:ch13-profiling-dataset-larger-than-memory
# Caption: Profiling a dataset larger than memory

import duckdb

con = duckdb.connect()

# No load step. DuckDB reads the Parquet metadata, prunes row groups
# using the WHERE clause, and streams only what it needs.
profile = con.execute("""
    SELECT
        sensor,
        count(*)                                        AS n,
        count(*) FILTER (WHERE value IS NULL)           AS n_null,
        count(*) FILTER (WHERE value IN (-9999, -999))  AS n_sentinel,
        median(value)                                   AS median,
        quantile_cont(value, 0.01)                      AS p01,
        quantile_cont(value, 0.99)                      AS p99
    FROM read_parquet('data/processed/readings/**/*.parquet',
                      hive_partitioning = true)
    WHERE month >= '2025-01'
    GROUP BY sensor
    ORDER BY n DESC
""").df()
print(profile)
