# Extracted from chapters/13/chapter13.tex:349-370
# Label: lst:ch12-graph-diagnostics-reveal-data-quality
# Caption: Graph diagnostics that reveal data-quality problems

def relationship_shape(df, left: str, right: str) -> pd.Series:
    """Degree distribution of a two-column relationship.

    Answers the question every join assumes: is this one-to-one,
    one-to-many, or many-to-many? Chapter 4's cardinality assertion
    encodes the answer; this measures it.
    """
    l_deg = df.groupby(left, observed=True)[right].nunique()
    r_deg = df.groupby(right, observed=True)[left].nunique()

    return pd.Series({
        "left_n": l_deg.size, "right_n": r_deg.size,
        "left_deg_max": int(l_deg.max()), "left_deg_p50": l_deg.median(),
        "right_deg_max": int(r_deg.max()), "right_deg_p50": r_deg.median(),
        "is_one_to_one": bool(l_deg.max() == 1 and r_deg.max() == 1),
        "is_many_to_many": bool(l_deg.max() > 1 and r_deg.max() > 1),
        "orphan_left": int((l_deg == 0).sum()),
    })

print(relationship_shape(pen_assignments, "pen_id", "operator_id"))
