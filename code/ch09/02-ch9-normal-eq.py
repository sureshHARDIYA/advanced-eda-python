# Extracted from chapters/9/chapter9.tex:178-194
# Label: lst:ch9-normal-eq
# Caption: Multiple regression via the normal equations

def multiple_ols(X, y, add_intercept=True):
    # Solved with lstsq rather than an explicit inverse: forming
    # (X'X)^-1 directly squares the condition number and loses
    # precision on collinear predictors, which is common in practice.
    X = np.asarray(X, float); y = np.asarray(y, float)
    if add_intercept:
        X = np.column_stack([np.ones(len(X)), X])
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)

    resid = y - X @ beta
    n, p = X.shape
    sigma2 = (resid ** 2).sum() / (n - p)
    cov = sigma2 * np.linalg.pinv(X.T @ X)
    return {"beta": beta, "se": np.sqrt(np.diag(cov)),
            "sigma": np.sqrt(sigma2), "df": n - p, "resid": resid}
