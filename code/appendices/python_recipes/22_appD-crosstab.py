# Crosstab that counts what others drop
# Appendix (python-recipes), listing lst:appD-crosstab

def honest_crosstab(df, rows, cols, thin=30):
    """Keep NA as a category and report thin cells; a crosstab
    that drops missing rows and hides small denominators is
    quietly describing a different dataset."""
    tab = pd.crosstab(df[rows], df[cols], margins=True, dropna=False)
    counts = tab.drop(index="All", columns="All")
    thin_cells = counts[counts.lt(thin)].stack()
    if len(thin_cells):
        print(f"{len(thin_cells)} cells under n={thin}:")
        print(thin_cells.to_string())
    return tab

# honest_crosstab(readings, rows="site_id", cols="sensor")
