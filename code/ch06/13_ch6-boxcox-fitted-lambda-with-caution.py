# Box-Cox with the fitted lambda treated as a finding
# Chapter 6, listing lst:ch6-boxcox-fitted-lambda-with-caution

def power_transform_report(s: pd.Series) -> dict:
    """Fit Box-Cox lambda (Yeo-Johnson when values are not positive).

    Round the fitted lambda to the nearest interpretable member:
    a difference on the lambda=0.5 scale has no name, while 'square
    root of feed mass' at least admits a sentence. The fitted value
    is a finding about HOW skewed the data is; the rounded value is
    the transform you should actually apply.
    """
    x = s.dropna().to_numpy()
    if (x > 0).all():
        _, lam = stats.boxcox(x)
        family = "box-cox"
    else:
        _, lam = stats.yeojohnson(x)
        family = "yeo-johnson"

    named = {1.0: "identity", 0.5: "sqrt", 0.0: "log", -1.0: "reciprocal"}
    nearest = min(named, key=lambda v: abs(v - lam))
    return {"family": family, "lambda_fitted": round(lam, 2),
            "lambda_use": nearest, "reading": named[nearest]}

print(power_transform_report(feed_events["qty_kg"]))
