# Extracted from appendices/python-recipes.tex:111-122
# Label: lst:appD-units
# Caption: Detect a unit change from the distribution

def unit_change_scan(df, value, ts, freq="W"):
    """Rank periods by |log10| of the period-over-period median ratio.

    A units change lands near an integer; ordinary volatility does not.
    """
    weekly = df.set_index(ts)[value].resample(freq).median().to_frame("median")
    weekly["ratio"] = weekly["median"] / weekly["median"].shift(1)
    weekly["log10_ratio"] = np.log10(weekly["ratio"])
    return weekly.dropna().sort_values("log10_ratio", key=np.abs,
                                       ascending=False).head(10)
