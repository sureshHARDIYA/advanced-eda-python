# Extracted from chapters/17/chapter17.tex:181-194
# Label: lst:ch17-bootstrap
# Caption: Interval for the effect within the oldest site stratum

from seaops.stats import block_bootstrap_ci, effect_size

old_sites = joined[joined["site_age_years"] > 8]
auto = old_sites[old_sites["automated_feeding"]]["fcr"]
manual = old_sites[~old_sites["automated_feeding"]]["fcr"]

print(effect_size(manual, auto))
# absolute_diff: -0.021, relative_diff_pct: -1.7, robust_d: -0.11

ci = block_bootstrap_ci(auto - manual.median(), block="14D")
print(ci)
# estimate -0.021, lo -0.058, hi 0.017  -> interval includes zero
