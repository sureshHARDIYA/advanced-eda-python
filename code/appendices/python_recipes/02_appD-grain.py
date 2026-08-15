# Grain test with violation classification
# Appendix (python-recipes), listing lst:appD-grain

def check_grain(df, key, payload):
    """Test a grain hypothesis and classify any violations.

    Returns (n_violations, n_redelivery, n_key_too_coarse). The split
    matters: redelivery is safe to collapse, a too-coarse key is not.
    """
    dupes = df.duplicated(subset=key, keep=False)
    if not dupes.any():
        return 0, 0, 0
    grp = df[dupes].groupby(key, observed=True)
    varies = grp[payload].nunique(dropna=False).gt(1).any(axis=1)
    return int(dupes.sum()), int((~varies).sum()), int(varies.sum())
