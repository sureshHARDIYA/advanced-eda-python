# Extracted from chapters/6/chapter6.tex:151-168
# Label: lst:ch6-shape
# Caption: Shape measures, classical and robust side by side

def shape_measures(s):
    # Classical moments and their robust counterparts. Large
    # disagreement means the moments are describing contamination.
    s = s.dropna()
    q = s.quantile([0.01, 0.25, 0.5, 0.75, 0.99])
    iqr = q[0.75] - q[0.25]

    # Bowley's robust skewness: quartile-based, breakdown 0.25.
    bowley = ((q[0.75] + q[0.25] - 2 * q[0.5]) / iqr) if iqr else np.nan
    return pd.Series({
        "skewness": s.skew(),
        "bowley_skewness": bowley,
        "excess_kurtosis": s.kurtosis(),
        "upper_tail_iqr": (q[0.99] - q[0.5]) / iqr if iqr else np.nan,
        "lower_tail_iqr": (q[0.5] - q[0.01]) / iqr if iqr else np.nan,
    })
