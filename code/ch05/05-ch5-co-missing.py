# Extracted from chapters/5/chapter5.tex:312-321
# Label: lst:ch5-co-missing
# Caption: Which fields go missing together

def co_missingness(df, cols=None, min_pairs=1):
    # Correlation between the MISSINGNESS indicators, not the values.
    # Fields that vanish together came from the same source, the same
    # form page, or the same failed join.
    cols = cols or [c for c in df.columns if df[c].isna().any()]
    ind = df[cols].isna().astype(int)
    ind = ind.loc[:, ind.sum() >= min_pairs]
    return ind.corr()
