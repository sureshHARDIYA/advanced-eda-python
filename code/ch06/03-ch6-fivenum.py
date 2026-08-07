# Extracted from chapters/6/chapter6.tex:200-219
# Label: lst:ch6-fivenum
# Caption: Five-number summary with the box plot fences made explicit

def five_number(s, whisker=1.5):
    # The summary plus the fences a box plot would draw. Making the
    # fences explicit stops people reading whisker ends as extremes:
    # the whisker stops at the last point INSIDE the fence.
    s = s.dropna()
    q1, med, q3 = s.quantile([0.25, 0.5, 0.75])
    iqr = q3 - q1
    lower_fence, upper_fence = q1 - whisker * iqr, q3 + whisker * iqr
    inside = s[(s >= lower_fence) & (s <= upper_fence)]
    return pd.Series({
        "min": s.min(), "q1": q1, "median": med, "q3": q3, "max": s.max(),
        "iqr": iqr,
        "lower_fence": lower_fence, "upper_fence": upper_fence,
        "whisker_low": inside.min(), "whisker_high": inside.max(),
        "n_beyond_fences": int((~s.between(lower_fence, upper_fence)).sum()),
        "pct_beyond_fences": round(
            100 * (~s.between(lower_fence, upper_fence)).mean(), 2),
    })
