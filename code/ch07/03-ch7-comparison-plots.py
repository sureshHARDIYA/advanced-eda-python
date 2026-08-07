# Extracted from chapters/7/chapter7.tex:290-318
# Label: lst:ch7-comparison-plots
# Caption: Box, violin, and strip on the same data, for comparison

def comparison_panel(df, value, group, max_points=400):
    # The same comparison three ways. Run this once on your own data
    # and the trade-offs stop being abstract.
    groups = [g[value].dropna().to_numpy()
              for _, g in df.groupby(group, observed=True)]
    labels = [str(k) for k, _ in df.groupby(group, observed=True)]

    fig, axes = plt.subplots(1, 3, figsize=(12, 3.4), sharey=True)
    axes[0].boxplot(groups, tick_labels=labels, showfliers=True)
    axes[0].set_title("box: summary only")

    axes[1].violinplot(groups, showmedians=True)
    axes[1].set_xticks(range(1, len(labels) + 1))
    axes[1].set_xticklabels(labels)
    axes[1].set_title("violin: shape, incl. multimodality")

    rng = np.random.default_rng(SEED)
    for i, g in enumerate(groups, start=1):
        pick = g if len(g) <= max_points else rng.choice(g, max_points,
                                                         replace=False)
        jitter = rng.normal(0, 0.05, len(pick))
        axes[2].plot(i + jitter, pick, "o", ms=2, alpha=0.35,
                     color="#31688e")
    axes[2].set_xticks(range(1, len(labels) + 1))
    axes[2].set_xticklabels(labels)
    axes[2].set_title("strip: every observation")
    return fig
