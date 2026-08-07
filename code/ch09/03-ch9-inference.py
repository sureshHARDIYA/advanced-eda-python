# Extracted from chapters/9/chapter9.tex:214-230
# Label: lst:ch9-inference
# Caption: Slope inference, reported as an interval first

from scipy import stats as st

def slope_inference(x, y, alpha=0.05, null_value=0.0):
    # Reports the interval before the p-value, deliberately. Chapter 11
    # argues that at large n the p-value stops carrying information
    # while the interval keeps carrying all of it.
    f = simple_ols(x, y)
    tcrit = st.t.ppf(1 - alpha / 2, df=f["n"] - 2)
    lo = f["b1"] - tcrit * f["se_b1"]
    hi = f["b1"] + tcrit * f["se_b1"]
    tstat = (f["b1"] - null_value) / f["se_b1"]
    p = 2 * (1 - st.t.cdf(abs(tstat), df=f["n"] - 2))
    return {"slope": f["b1"], "ci_low": lo, "ci_high": hi,
            "se": f["se_b1"], "t": tstat, "p_value": p,
            "df": f["n"] - 2}
