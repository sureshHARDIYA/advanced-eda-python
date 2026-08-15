# Never join without asserting the expected cardinality
# Chapter 4, listing lst:ch4-never-join-without-asserting-expected

def safe_merge(left: pd.DataFrame, right: pd.DataFrame, on, how="left",
               expect: str = "m:1") -> pd.DataFrame:
    """Merge with the expected relationship stated up front.

    pandas validates the relationship natively; the value added here
    is the row-count assertion, which also catches the case where the
    merge is technically valid but drops rows you expected to keep.
    """
    before = len(left)
    out = left.merge(right, on=on, how=how, validate=expect)

    if how == "left" and len(out) != before:
        raise AssertionError(
            f"left join changed row count {before:,} -> {len(out):,}. "
            f"Key {on} is not unique in the right frame."
        )
    return out

readings = safe_merge(readings, sites, on="site_id", expect="m:1")
