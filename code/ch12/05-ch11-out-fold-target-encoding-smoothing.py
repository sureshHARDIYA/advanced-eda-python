# Extracted from chapters/12/chapter12.tex:237-268
# Label: lst:ch11-out-fold-target-encoding-smoothing
# Caption: Out-of-fold target encoding with smoothing

from sklearn.model_selection import KFold

def target_encode_oof(train, test, col, target, n_splits=5,
                      smoothing=20, seed=SEED):
    """Target encoding computed out-of-fold, with shrinkage.

    Two protections. Out-of-fold means a row's own target never enters
    its own encoding. Smoothing shrinks small categories toward the
    global mean, so a category with three observations does not get a
    confident and meaningless value.
    """
    global_mean = train[target].mean()
    oof = pd.Series(np.nan, index=train.index, name=f"{col}_te")

    kf = KFold(n_splits=n_splits, shuffle=True, random_state=seed)
    for fit_idx, enc_idx in kf.split(train):
        fit = train.iloc[fit_idx]
        stats = fit.groupby(col, observed=True)[target].agg(["mean", "count"])
        shrunk = ((stats["mean"] * stats["count"] + global_mean * smoothing)
                  / (stats["count"] + smoothing))
        oof.iloc[enc_idx] = train.iloc[enc_idx][col].map(shrunk).to_numpy()

    # Test uses statistics from the FULL training set, which is legitimate:
    # the test targets were never involved.
    stats = train.groupby(col, observed=True)[target].agg(["mean", "count"])
    shrunk = ((stats["mean"] * stats["count"] + global_mean * smoothing)
              / (stats["count"] + smoothing))
    test_te = test[col].map(shrunk).fillna(global_mean)

    return oof.fillna(global_mean), test_te
