"""Zero-copy intake with DuckDB — Gemini review, Phase 2.

Loading a multi-million-row readings table into pandas just to compute a few
per-segment rates is how modest machines run out of memory. DuckDB reads the
Parquet file directly and returns only the bounded summary you asked for; you
materialise into pandas *after* the aggregation, not before.

    python examples/duckdb_intake.py

Requires the `duckdb` extra:  pip install -e ".[duckdb]"
"""

from __future__ import annotations

import tempfile
from pathlib import Path

import duckdb

from seaops import generate

# The one query the intake pass exists for: where do the sentinels live?
SENTINEL_SCAN = """
SELECT
    site_id,
    sensor,
    COUNT(*)                                              AS total_rows,
    COUNT(DISTINCT pen_id)                                AS unique_pens,
    ROUND(COUNT(*) FILTER (WHERE value = -9999) * 100.0
          / COUNT(*), 3)                                  AS sentinel_pct
FROM read_parquet($path)
GROUP BY site_id, sensor
ORDER BY sentinel_pct DESC, site_id
LIMIT 10;
"""


def main() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "readings.parquet"
        # In a real project this file already exists on disk; here we make one.
        generate()["readings"].to_parquet(path, index=False)
        size_mb = path.stat().st_size / 1e6

        con = duckdb.connect()
        # DuckDB never loads the whole file into Python — it scans Parquet and
        # returns only these ~10 summary rows.
        result = con.execute(SENTINEL_SCAN, {"path": str(path)}).fetchdf()

    print(f"scanned {size_mb:.1f} MB of Parquet without loading it into pandas\n")
    print(result.to_string(index=False))
    print("\nNO-NO is where the failed sensors cluster — exactly the segment the "
          "book's missingness-by-segment query is built to surface.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
