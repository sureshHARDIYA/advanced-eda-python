# Extracted from chapters/9/chapter9.tex:348-367
# Label: lst:ch9-extrapolation
# Caption: Refusing to extrapolate silently

def predict_guarded(x, y, x0, max_extrapolation=0.05):
    # Predicts, but refuses quietly-dangerous extrapolation. The
    # tolerance is expressed as a fraction of the observed range,
    # so it means the same thing on any variable.
    x = np.asarray(x, float)
    lo, hi = x.min(), x.max()
    span = hi - lo
    x0 = np.atleast_1d(np.asarray(x0, float))

    outside = (x0 < lo - max_extrapolation * span) | \
              (x0 > hi + max_extrapolation * span)
    if outside.any():
        raise ValueError(
            f"{outside.sum()} of {len(x0)} points lie more than "
            f"{max_extrapolation:.0%} of the observed range outside "
            f"[{lo:.3g}, {hi:.3g}]. The model has no evidence there; "
            "predict deliberately or widen the training range.")
    return prediction_bands(x, y, x0)
