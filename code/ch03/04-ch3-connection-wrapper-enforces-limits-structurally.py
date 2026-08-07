# Extracted from chapters/3/chapter3.tex:338-368
# Label: lst:ch3-connection-wrapper-enforces-limits-structurally
# Caption: A connection wrapper that enforces limits structurally

import duckdb
import pandas as pd

MAX_ROWS = 5_000_000

def safe_query(sql: str, limit: int = MAX_ROWS) -> pd.DataFrame:
    """Read-only query with a hard row cap.

    The cap is here rather than in the prompt because a prompt is a
    request and a wrapper is a guarantee. Anything that needs more
    than MAX_ROWS rows is an aggregation problem, not a fetch problem.
    """
    forbidden = ("insert", "update", "delete", "drop", "create", "attach")
    lowered = sql.lower()
    if any(word in lowered.split() for word in forbidden):
        raise PermissionError(f"write operation refused: {sql[:80]}")

    con = duckdb.connect("data/warehouse.duckdb", read_only=True)
    try:
        df = con.execute(f"SELECT * FROM ({sql}) LIMIT {limit}").df()
    finally:
        con.close()

    if len(df) == limit:
        raise RuntimeError(
            f"query hit the {limit:,} row cap; results are truncated "
            "and any aggregate over them is wrong. Aggregate in SQL."
        )
    return df
