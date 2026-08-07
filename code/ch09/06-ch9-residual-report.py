# Extracted from chapters/9/chapter9.tex:448-470
# Label: lst:ch9-residual-report
# Caption: Residual diagnostics that each name one assumption

def residual_report(x, y):
    # Four numbers, four distinct diagnoses. The point is to identify
    # WHICH assumption failed, not to score the model.
    f = simple_ols(x, y)
    x = np.asarray(x, float)
    fitted = f["b0"] + f["b1"] * x
    r = f["resid"]

    lo, hi = np.quantile(fitted, [0.25, 0.75])
    spread_lo = r[fitted <= lo].std()
    spread_hi = r[fitted >= hi].std()
    mad = 1.4826 * np.median(np.abs(r - np.median(r)))

    return pd.Series({
        "n": f["n"],
        "r_squared": 1 - (r ** 2).sum() / ((y - np.mean(y)) ** 2).sum(),
        "curvature": np.corrcoef(r, (x - x.mean()) ** 2)[0, 1],
        "spread_ratio": spread_hi / spread_lo if spread_lo else np.nan,
        "resid_skew": pd.Series(r).skew(),
        "max_resid_mads": np.abs(r).max() / mad if mad else np.nan,
    })
