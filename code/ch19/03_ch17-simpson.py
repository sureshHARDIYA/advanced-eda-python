# Simpson check on the pilot comparison
# Chapter 19, listing lst:ch17-simpson

from seaops.relationships import simpson_check

check = simpson_check(joined, x="automated_feeding_int",
                      y="fcr", by="site_id")
print(check[["site_id", "n", "slope", "pooled_slope", "sign_disagrees"]])

# pooled slope favours automation at every reading of the fleet,
# but only 2 of the 4 pilot sites show an improvement within-site.
