# Sample size before data, or the test is theatre
# Chapter 12, listing lst:ch12h-ab-sample-size-before-data

def ab_sample_size(mde: float, sd: float, alpha=0.05, power=0.80) -> dict:
    """Per-arm n to detect a difference of `mde` in a metric with
    standard deviation `sd`.

    n per arm = 2 * (z_alpha/2 + z_power)^2 * (sd / mde)^2

    The quadratic dependence on sd/mde is the lesson: halving the
    detectable effect quadruples the required data. Estimate sd from
    historical data at the SAME grain as the experiment unit.
    """
    z_a = stats.norm.ppf(1 - alpha / 2)
    z_b = stats.norm.ppf(power)
    n = 2 * (z_a + z_b) ** 2 * (sd / mde) ** 2
    return {"n_per_arm": int(np.ceil(n)), "mde": mde,
            "assumed_sd": sd, "alpha": alpha, "power": power}

# Detect a 0.2 mg/L oxygen change; pen-week medians have sd ~ 0.9.
print(ab_sample_size(mde=0.2, sd=0.9))
