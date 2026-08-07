# Extracted from chapters/13/chapter13.tex:96-108
# Label: lst:ch12-grouping-tail-stated-reproducible-rule
# Caption: Grouping the tail with a stated, reproducible rule

def group_rare(s: pd.Series, min_count: int = 50,
               other: str = "__OTHER__") -> pd.Series:
    """Collapse rare levels into an explicit OTHER category.

    The threshold is a decision and belongs in the contract. Deriving
    it from the data each run means the encoding changes silently
    when the data does, which breaks any model trained on it.
    """
    counts = s.value_counts()
    keep = counts[counts >= min_count].index
    return s.where(s.isin(keep), other).astype("category")
