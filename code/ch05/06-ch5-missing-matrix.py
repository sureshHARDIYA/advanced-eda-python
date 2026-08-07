# Extracted from chapters/5/chapter5.tex:357-375
# Label: lst:ch5-missing-matrix
# Caption: A missingness matrix without an extra dependency

def missingness_matrix(df, cols=None, max_rows=2000):
    # Rows on the vertical axis in their original order, columns
    # across. Preserving row order is the whole point: if rows are
    # time-ordered, a band is an outage rather than a rate.
    cols = cols or list(df.columns)
    sub = df[cols]
    if len(sub) > max_rows:                 # thin, do not sample
        sub = sub.iloc[:: max(len(sub) // max_rows, 1)]

    fig, ax = plt.subplots(figsize=(9, 4))
    ax.imshow(sub.isna().to_numpy(), aspect="auto", cmap="binary",
              interpolation="nearest")
    ax.set_xticks(range(len(cols)))
    ax.set_xticklabels(cols, rotation=60, ha="right", fontsize=7)
    ax.set_ylabel("row order")
    ax.grid(False)
    return fig
