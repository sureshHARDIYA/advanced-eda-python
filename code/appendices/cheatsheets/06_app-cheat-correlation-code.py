# Correlation screen with pair counts
# Appendix (eda-cheatsheets), listing lst:app-cheat-correlation-code

numeric = df.select_dtypes("number")
corr = numeric.corr(method="spearman", min_periods=200)
n_pairs = numeric.notna().astype(int).T @ numeric.notna().astype(int)

screen = (
    corr.where(~pd.eye(len(corr), dtype=bool))
        .stack()
        .rename("spearman")
        .to_frame()
        .join(n_pairs.stack().rename("n"))
        .query("n >= 200")
        .assign(abs_r=lambda d: d["spearman"].abs())
        .sort_values("abs_r", ascending=False)
)
