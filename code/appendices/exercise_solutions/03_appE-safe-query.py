# A query wrapper that raises on truncation
# Appendix (exercise-solutions), listing lst:appE-safe-query

import pandas as pd

MAX_ROWS = 1_000_000

def safe_query(sql: str, con, max_rows: int = MAX_ROWS) -> pd.DataFrame:
    """Fetch max_rows + 1 and raise if the extra row arrives.

    A silently truncated extract is worse than a failed one: the
    failed one gets fixed, the truncated one gets analysed.
    """
    df = pd.read_sql(f"{sql} LIMIT {max_rows + 1}", con)
    if len(df) > max_rows:
        raise RuntimeError(
            f"query returned more than {max_rows:,} rows; "
            "add a filter or aggregate in the warehouse instead")
    return df

# Prove it fires: readings has ~40M rows, far past the cap.
safe_query("SELECT * FROM readings", con)   # raises RuntimeError
