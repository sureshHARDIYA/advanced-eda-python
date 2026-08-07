# Extracted from chapters/7/chapter7.tex:379-409
# Label: lst:ch7-heatmap
# Caption: A correlation heatmap that can actually be read

def correlation_heatmap(df, cols, method="spearman", annotate=True):
    # Spearman by default, per Chapter 8. Clustered ordering, masked
    # upper triangle, and numbers when the matrix is small enough to
    # carry them.
    from scipy.cluster.hierarchy import leaves_list, linkage
    from scipy.spatial.distance import squareform

    corr = df[cols].corr(method=method)
    dist = 1 - corr.abs()
    order = leaves_list(linkage(squareform(dist.to_numpy(), checks=False),
                                method="average"))
    corr = corr.iloc[order, order]

    mask = np.triu(np.ones_like(corr, dtype=bool), k=1)
    shown = corr.mask(mask)

    fig, ax = plt.subplots(figsize=(1.0 * len(cols) + 2,) * 2)
    im = ax.imshow(shown, cmap="RdBu_r", vmin=-1, vmax=1)
    ax.set_xticks(range(len(corr))); ax.set_yticks(range(len(corr)))
    ax.set_xticklabels(corr.columns, rotation=60, ha="right", fontsize=8)
    ax.set_yticklabels(corr.index, fontsize=8)
    ax.grid(False)
    if annotate and len(cols) <= 12:
        for i in range(len(corr)):
            for j in range(i + 1):
                ax.text(j, i, f"{corr.iloc[i, j]:.2f}", ha="center",
                        va="center", fontsize=7)
    fig.colorbar(im, ax=ax, fraction=0.045, label=f"{method} correlation")
    return fig
