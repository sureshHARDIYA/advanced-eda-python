# Extracted from chapters/9/chapter9.tex:588-616
# Label: lst:ch9-worked
# Caption: The full sequence, from shape to guarded prediction

# 1. LOOK first. Never fit before seeing the shape (Chapter 7).
sub = joined.query("site_id == 'NO-TR'")[["feed_kg", "growth_rate"]].dropna()
smooth = sm.nonparametric.lowess(sub["growth_rate"], sub["feed_kg"], frac=0.3)

# 2. Fit, and read the interval rather than the point estimate.
inf = slope_inference(sub["feed_kg"], sub["growth_rate"])
print(f"slope {inf['slope']:.4f}  95% CI "
      f"[{inf['ci_low']:.4f}, {inf['ci_high']:.4f}]")

# 3. Diagnose before believing. Which assumption, if any, failed?
print(residual_report(sub["feed_kg"], sub["growth_rate"]))

# 4. Check the fit is not carried by one row.
print(influence_report(sub["feed_kg"], sub["growth_rate"]))

# 5. Predict INSIDE the range, with the correct interval, and let the
#    guard refuse anything else.
bands = predict_guarded(sub["feed_kg"], sub["growth_rate"],
                        x0=[sub["feed_kg"].median()])
print(bands[["fit", "mean_lo", "mean_hi", "pred_lo", "pred_hi"]])

# 6. Ask what the study could have detected, before reporting anything
#    as absent.
print(achieved_power(len(sub), effect=0.02,
                     sigma=simple_ols(sub["feed_kg"],
                                      sub["growth_rate"])["sigma"],
                     sd_x=sub["feed_kg"].std()))
