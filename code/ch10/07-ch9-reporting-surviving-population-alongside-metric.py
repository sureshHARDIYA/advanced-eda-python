# Extracted from chapters/10/chapter10.tex:355-366
# Label: lst:ch9-reporting-surviving-population-alongside-metric
# Caption: Reporting the surviving population alongside the metric

def cohort_with_survival(df, entity, ts, value, **kw):
    """The metric table and the count table, together.

    Never publish the first without the second. A cell backed by four
    surviving pens is not comparable to one backed by two hundred,
    and the improvement across the row is usually attrition.
    """
    metric = cohort_table(df, entity, ts, value, **kw)
    counts = cohort_table(df.assign(_one=1), entity, ts, "_one", **kw)
    return metric, counts.notna().astype(int) * counts.count(axis=1).max()
