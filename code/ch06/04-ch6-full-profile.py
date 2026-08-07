# Extracted from chapters/6/chapter6.tex:237-256
# Label: lst:ch6-full-profile
# Caption: The full descriptive profile

def describe_fully(s):
    # Everything above in one row per variable. The three derived
    # ratios at the end are the ones I actually read: each compares a
    # classical measure against its robust counterpart, and a large
    # gap means the classical one is describing contamination.
    s = s.dropna()
    c, sp, sh = centres(s), five_number(s), shape_measures(s)
    mad = 1.4826 * (s - s.median()).abs().median()

    return pd.concat([c, sp, sh, pd.Series({
        "sd": s.std(),
        "mad_scaled": mad,
        "cv": s.std() / s.mean() if s.mean() else np.nan,
        "sd_to_mad": s.std() / mad if mad else np.nan,
        "mean_to_median": s.mean() / s.median() if s.median() else np.nan,
        "skew_ratio": (s.skew() / sh["bowley_skewness"]
                       if sh["bowley_skewness"] else np.nan),
    })])
