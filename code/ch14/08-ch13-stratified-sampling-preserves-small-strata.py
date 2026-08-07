# Extracted from chapters/14/chapter14.tex:320-350
# Label: lst:ch13-stratified-sampling-preserves-small-strata
# Caption: Stratified sampling that preserves small strata

def stratified_sample(df, strata: list[str], n_per_stratum=5_000,
                      seed=SEED):
    """Sample within strata, keeping small strata whole.

    Uniform sampling at 1% leaves 4 rows from a stratum with 400.
    Any conclusion about that stratum then rests on 4 observations.
    Sampling within strata keeps every group analysable, at the cost
    of no longer being representative of overall proportions, which
    must be stated wherever the sample is used.
    """
    return (df.groupby(strata, observed=True, group_keys=False)
              .apply(lambda g: g.sample(min(len(g), n_per_stratum),
                                        random_state=seed)))

def outlier_preserving_sample(df, value, frac=0.01, tail_q=0.999,
                              seed=SEED):
    """A random sample of the bulk plus every extreme observation.

    Keeps the mass for distributional work and every tail point for
    anomaly work. The resulting frame is NOT representative: weight
    by the inverse sampling fraction before computing any statistic
    about the population.
    """
    hi = df[value].quantile(tail_q)
    lo = df[value].quantile(1 - tail_q)
    tail = df[(df[value] >= hi) | (df[value] <= lo)]
    bulk = df.drop(tail.index).sample(frac=frac, random_state=seed)
    return pd.concat([bulk.assign(_weight=1 / frac),
                      tail.assign(_weight=1.0)])
