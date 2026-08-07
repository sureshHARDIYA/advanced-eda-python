# Extracted from chapters/5/chapter5.tex:291-305
# Label: lst:ch5-per-sample
# Caption: Missingness per row, and what the distribution reveals

def missingness_per_row(df, cols=None):
    # Rows grouped by HOW MANY fields they are missing. A smooth
    # decline is random loss; a spike at a particular count usually
    # means a whole source system or form section failed.
    cols = cols or df.columns
    n_missing = df[cols].isna().sum(axis=1)
    dist = (n_missing.value_counts().sort_index()
            .rename_axis("fields_missing").rename("rows").to_frame())
    dist["pct"] = (100 * dist["rows"] / len(df)).round(2)
    dist["cumulative_pct"] = dist["pct"].cumsum().round(2)
    return dist

print(missingness_per_row(feed_events))
