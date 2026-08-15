# Walk-forward evaluation with an embargo gap
# Chapter 14, listing lst:ch13m-walk-forward-grouped-split

def walk_forward(df, ts: str, n_folds=5, embargo="4D"):
    """Yield (train_idx, test_idx) stepping a time cutoff forward.

    The embargo drops rows within `embargo` before each cutoff from
    training: they had not settled at the time the model would have
    been fitted, per the arrival-lag profile. Skipping the embargo
    is a small, silent optimism in every score.
    """
    t = pd.to_datetime(df[ts])
    cuts = pd.Series(t.quantile(np.linspace(0.5, 0.9, n_folds)))
    gap = pd.Timedelta(embargo)
    for cut in cuts:
        train = df.index[t < (cut - gap)]
        test = df.index[(t >= cut) & (t < cut + (t.max() - cut) / n_folds)]
        if len(train) and len(test):
            yield train, test

maes = []
for tr, te in walk_forward(pen_day, "date"):
    model.fit(X.loc[tr], y.loc[tr])
    maes.append((y.loc[te] - model.predict(X.loc[te])).abs().mean())
print(f"MAE {np.mean(maes):.1f} +/- {np.std(maes):.1f} across folds")
