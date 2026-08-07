# Extracted from chapters/11/chapter11.tex:131-155
# Label: lst:ch10-block-bootstrap-autocorrelated-series
# Caption: Block bootstrap for autocorrelated series

def block_bootstrap_ci(s: pd.Series, statistic=np.median,
                       block="7D", n_boot=1000, alpha=0.05, seed=SEED):
    """Resample contiguous blocks, preserving local dependence.

    Choose a block length longer than the autocorrelation decays.
    Too short and you are back to the naive bootstrap; too long and
    you have too few blocks to resample.
    """
    rng = np.random.default_rng(seed)
    s = s.dropna().sort_index()
    blocks = [g.to_numpy() for _, g in s.groupby(pd.Grouper(freq=block))
              if len(g)]
    k = len(blocks)
    if k < 20:
        raise ValueError(f"only {k} blocks; use a shorter block length")

    stats = []
    for _ in range(n_boot):
        pick = rng.integers(0, k, size=k)
        stats.append(statistic(np.concatenate([blocks[i] for i in pick])))
    lo, hi = np.quantile(stats, [alpha / 2, 1 - alpha / 2])
    return {"estimate": statistic(s.to_numpy()), "lo": lo, "hi": hi,
            "n_blocks": k}
