# Extracted from chapters/1/chapter1.tex:618-630
# Label: lst:ch1-detecting-identifier-reuse-through-attribute
# Caption: Detecting identifier reuse through attribute discontinuity

# A pen does not move between sites. If a pen_id appears under more than
# one site_id, the identifier has been reused or the data is wrong.
sites_per_pen = (
    readings.groupby("pen_id", observed=True)["site_id"]
    .nunique()
    .sort_values(ascending=False)
)

suspect = sites_per_pen[sites_per_pen > 1]
print(f"pen_ids appearing at multiple sites: {len(suspect)}")
print(suspect.head())
