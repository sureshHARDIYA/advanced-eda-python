# Extracted from chapters/12/chapter12.tex:288-307
# Label: lst:ch11-stability-feature-s-distribution-across
# Caption: Stability of a feature's distribution across periods

def feature_stability(df, feature, ts, freq="M"):
    """Track a feature's robust summary over time.

    Watch three things: the median (level shift), the scaled MAD
    (spread change), and the missing rate (availability change).
    The third is the one that breaks pipelines and the one people
    forget to monitor.
    """
    d = df.assign(_p=df[ts].dt.to_period(freq))
    out = d.groupby("_p").agg(
        n=(feature, "size"),
        median=(feature, "median"),
        mad=(feature, lambda s: 1.4826 * (s - s.median()).abs().median()),
        pct_missing=(feature, lambda s: 100 * s.isna().mean()),
    )
    ref = out["median"].iloc[0]
    out["median_drift_pct"] = 100 * (out["median"] - ref) / abs(ref)
    return out
