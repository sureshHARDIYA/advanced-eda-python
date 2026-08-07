# Extracted from chapters/6/chapter6.tex:59-78
# Label: lst:ch6-centres
# Caption: All measures of centre, with the skew diagnostic

from scipy import stats as st

def centres(s):
    # Computing all of them together makes the ordering visible, and
    # the ordering is a free skew diagnostic that costs one line.
    s = s.dropna()
    out = {
        "mean": s.mean(),
        "median": s.median(),
        "mode": s.mode().iloc[0] if not s.mode().empty else np.nan,
        "trimmed_mean_10": st.trim_mean(s, 0.10),
    }
    if (s > 0).all():
        out["geometric_mean"] = st.gmean(s)
        out["harmonic_mean"] = st.hmean(s)
    # Right-skew: mean > median. Left-skew: mean < median.
    out["mean_minus_median"] = out["mean"] - out["median"]
    return pd.Series(out)
