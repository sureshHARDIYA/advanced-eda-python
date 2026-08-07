# Extracted from chapters/9/chapter9.tex:110-132
# Label: lst:ch9-ols-scratch
# Caption: Least squares from the definitions, to see the machinery

def simple_ols(x, y):
    # Deliberately from the formulas rather than a library call. Running
    # this once makes the standard errors below far less mysterious.
    x = np.asarray(x, float); y = np.asarray(y, float)
    n = len(x)
    xbar, ybar = x.mean(), y.mean()
    Sxx = ((x - xbar) ** 2).sum()
    Sxy = ((x - xbar) * (y - ybar)).sum()

    b1 = Sxy / Sxx
    b0 = ybar - b1 * xbar

    resid = y - (b0 + b1 * x)
    sse = (resid ** 2).sum()
    sigma2 = sse / (n - 2)              # two parameters estimated
    se_b1 = np.sqrt(sigma2 / Sxx)
    se_b0 = np.sqrt(sigma2 * (1 / n + xbar ** 2 / Sxx))

    return {"b0": b0, "b1": b1, "sigma": np.sqrt(sigma2),
            "se_b0": se_b0, "se_b1": se_b1, "n": n,
            "Sxx": Sxx, "resid": resid}
