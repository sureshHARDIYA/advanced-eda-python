# Extracted from chapters/14/chapter14.tex:178-189
# Label: lst:ch13-grain-check-from-chapter-1
# Caption: The grain check from Chapter 1, at scale

grain = con.execute("""
    SELECT count(*) AS violating_rows
    FROM (
        SELECT pen_id, sensor, sensor_serial, ts_utc, count(*) AS c
        FROM read_parquet('data/processed/readings/**/*.parquet')
        GROUP BY 1, 2, 3, 4
        HAVING count(*) > 1
    )
""").fetchone()[0]
print(f"rows violating contracted grain: {grain:,}")
