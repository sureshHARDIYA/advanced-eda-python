# Extracted from appendices/python-recipes.tex:77-91
# Label: lst:appD-safequery
# Caption: Read-only query wrapper with a truncation guard

def safe_query(sql, limit=5_000_000, path="data/warehouse.duckdb"):
    """Read-only query with a hard cap that RAISES on truncation."""
    forbidden = ("insert", "update", "delete", "drop", "create", "attach")
    if any(w in sql.lower().split() for w in forbidden):
        raise PermissionError(f"write operation refused: {sql[:80]}")
    con = duckdb.connect(path, read_only=True)
    try:
        df = con.execute(f"SELECT * FROM ({sql}) LIMIT {limit}").df()
    finally:
        con.close()
    if len(df) == limit:
        raise RuntimeError(f"hit the {limit:,} row cap; results truncated")
    return df
