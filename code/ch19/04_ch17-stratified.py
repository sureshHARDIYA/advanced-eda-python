# Conditioning on site age
# Chapter 19, listing lst:ch17-stratified

from seaops.relationships import stratified_association

strat = stratified_association(joined, x="automated_feeding_int",
                               y="fcr", by="site_age_years", bins=3)
print(strat[["stratum", "n", "spearman", "overall", "shrinkage"]])

# shrinkage is 0.71 in the oldest stratum and 0.09 in the newest:
# most of the apparent effect disappears once site age is held constant.
