# Extracted from chapters/7/chapter7.tex:523-547
# Label: lst:ch7-small-multiples-shared-scale-sorted
# Caption: Small multiples with a shared scale, sorted by effect

def small_multiples(df, value, ts, by, ncols=4, freq="W"):
    """One panel per group, shared axes, sorted by median.

    sharex and sharey are the entire point. Sorting means the reader
    can scan for the transition rather than hunting panel by panel.
    """
    weekly = (df.assign(_p=df[ts].dt.to_period(freq).dt.start_time)
                .groupby([by, "_p"], observed=True)[value].median()
                .reset_index())
    order = (weekly.groupby(by, observed=True)[value]
                   .median().sort_values(ascending=False).index)

    nrows = int(np.ceil(len(order) / ncols))
    fig, axes = plt.subplots(nrows, ncols, figsize=(3 * ncols, 2 * nrows),
                             sharex=True, sharey=True)
    for ax, key in zip(axes.ravel(), order):
        g = weekly[weekly[by] == key]
        ax.plot(g["_p"], g[value], lw=1, color="#31688e")
        ax.set_title(str(key), fontsize=8)
    for ax in axes.ravel()[len(order):]:
        ax.set_visible(False)
    fig.tight_layout()
    return fig
