# Extracted from chapters/12/chapter12.tex:95-113
# Label: lst:ch11-splitting-by-entity-not-by
# Caption: Splitting by entity, not by row

def entity_split(df, entity: str, test_frac=0.25, seed=SEED):
    """Split so that no entity appears on both sides.

    A random row split leaks whenever any feature aggregates over the
    entity. Splitting on the entity itself is the only reliable
    protection, and it costs nothing to do from the start.
    """
    rng = np.random.default_rng(seed)
    ents = df[entity].dropna().unique()
    rng.shuffle(ents)
    cut = int(len(ents) * (1 - test_frac))
    train_ents, test_ents = set(ents[:cut]), set(ents[cut:])

    train = df[df[entity].isin(train_ents)]
    test = df[df[entity].isin(test_ents)]
    assert not (set(train[entity]) & set(test[entity])), "entity overlap"
    return train, test
