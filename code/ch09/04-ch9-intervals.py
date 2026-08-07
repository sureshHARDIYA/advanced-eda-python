# Extracted from chapters/9/chapter9.tex:300-322
# Label: lst:ch9-intervals
# Caption: Both intervals, computed together so they cannot be confused

def prediction_bands(x, y, x0, alpha=0.05):
    # Returns both intervals at each x0. Computing them together is
    # deliberate: the failure mode is quoting one while meaning the
    # other, and seeing them side by side prevents it.
    f = simple_ols(x, y)
    x = np.asarray(x, float); x0 = np.atleast_1d(np.asarray(x0, float))
    xbar, n, Sxx, s = x.mean(), f["n"], f["Sxx"], f["sigma"]
    tcrit = st.t.ppf(1 - alpha / 2, df=n - 2)

    fit = f["b0"] + f["b1"] * x0
    leverage_term = 1 / n + (x0 - xbar) ** 2 / Sxx
    half_mean = tcrit * s * np.sqrt(leverage_term)
    half_pred = tcrit * s * np.sqrt(1 + leverage_term)

    return pd.DataFrame({
        "x0": x0, "fit": fit,
        "mean_lo": fit - half_mean, "mean_hi": fit + half_mean,
        "pred_lo": fit - half_pred, "pred_hi": fit + half_pred,
        # How far outside the observed range, in spreads of x:
        "extrapolation_z": (x0 - xbar) / x.std(),
    })
