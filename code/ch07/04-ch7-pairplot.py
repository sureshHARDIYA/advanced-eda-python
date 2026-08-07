# Extracted from chapters/7/chapter7.tex:331-361
# Label: lst:ch7-pairplot
# Caption: A pair plot that stays readable

def pair_plot(df, cols, sample=5000, hue=None):
    # Two constraints keep this useful: at most six columns, because
    # 36 panels is already at the limit of what anyone reads, and a
    # sample, because every panel overplots otherwise.
    if len(cols) > 6:
        raise ValueError(
            f"{len(cols)} columns gives {len(cols)**2} panels. Screen "
            "with the correlation table first and pair-plot the top few.")
    sub = df[cols + ([hue] if hue else [])].dropna()
    if len(sub) > sample:
        sub = sub.sample(sample, random_state=SEED)

    k = len(cols)
    fig, axes = plt.subplots(k, k, figsize=(2.1 * k, 2.1 * k))
    for i, ci in enumerate(cols):
        for j, cj in enumerate(cols):
            ax = axes[i, j]
            if i == j:
                ax.hist(sub[ci], bins=30, color="#31688e")
            else:
                ax.scatter(sub[cj], sub[ci], s=3, alpha=0.25,
                           color="#31688e", linewidths=0)
            if i == k - 1:
                ax.set_xlabel(cj, fontsize=8)
            if j == 0:
                ax.set_ylabel(ci, fontsize=8)
            ax.tick_params(labelsize=6)
    fig.tight_layout()
    return fig
