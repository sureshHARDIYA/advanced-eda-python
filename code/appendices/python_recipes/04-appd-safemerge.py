# Extracted from appendices/python-recipes.tex:66-75
# Label: lst:appD-safemerge
# Caption: Merge with an asserted cardinality

def safe_merge(left, right, on, how="left", expect="m:1"):
    """Merge with the expected relationship stated up front."""
    before = len(left)
    out = left.merge(right, on=on, how=how, validate=expect)
    if how == "left" and len(out) != before:
        raise AssertionError(
            f"left join changed row count {before:,} -> {len(out):,}")
    return out
