# The noise floor and the signal, measured separately
# Appendix (exercise-solutions), listing lst:appE-ks-threshold

import pandas as pd
from scipy import stats

def month_values(readings, site, month):
    m = readings["ts_utc"].dt.to_period("M") == month
    s = readings["site_id"] == site
    o = readings["sensor"] == "oxygen"
    return readings.loc[m & s & o, "value"].dropna()

aug = month_values(readings, "NO-VE", "2025-08")
sep = month_values(readings, "NO-VE", "2025-09")   # contains the outage

# Noise floor: adjacent ordinary months at an unaffected site.
a = month_values(readings, "NO-NO", "2025-07")
b = month_values(readings, "NO-NO", "2025-08")
floor = stats.ks_2samp(a, b).statistic

signal = stats.ks_2samp(aug, sep).statistic
threshold = floor + 0.5 * (signal - floor)   # nearer the floor

print(f"ordinary months: {floor:.3f}")
print(f"outage month:    {signal:.3f}")
print(f"threshold:       {threshold:.3f}")
