# A cross-tabulation with its assumptions on display
# Chapter 4, listing lst:ch4-crosstab-with-margins

xt = pd.crosstab(
    readings["site_id"], readings["sensor"],
    margins=True,                # totals expose thin rows
    dropna=False,                # missing categories are a finding
)
share = pd.crosstab(readings["site_id"], readings["sensor"],
                    normalize="index")   # rows sum to 1: mix per site

# Any cell under ~30 observations cannot support a comparison.
thin = xt.drop("All").drop(columns="All") < 30
print(f"{int(thin.to_numpy().sum())} site-sensor cells too thin to compare")
