# ADF and KPSS together, four outcomes, one verdict
# Chapter 12, listing lst:ch12h-stationarity-both-nulls

from statsmodels.tsa.stattools import adfuller, kpss

def stationarity_report(s: pd.Series, alpha=0.05) -> dict:
    """ADF (null: unit root) and KPSS (null: stationary), combined.

    Agreement is a verdict; disagreement is a diagnosis. ADF-reject
    with KPSS-reject usually means trend-stationary: stationary
    around a trend the KPSS level test picks up. Detrend and re-run.
    """
    x = s.dropna().to_numpy()
    adf_p = adfuller(x, autolag="AIC")[1]
    kpss_p = kpss(x, regression="c", nlags="auto")[1]

    adf_stat = adf_p < alpha          # rejects unit root
    kpss_stat = kpss_p >= alpha       # fails to reject stationarity
    verdict = {
        (True, True):  "stationary",
        (False, False): "unit root / random walk",
        (True, False): "trend-stationary: detrend, then re-test",
        (False, True): "underpowered: too little data to decide",
    }[(adf_stat, kpss_stat)]
    return {"n": len(x), "adf_p": adf_p, "kpss_p": kpss_p,
            "verdict": verdict}

weekly = (oxy.set_index("ts_utc")["value"]
             .resample("W").median())
print(stationarity_report(weekly))
