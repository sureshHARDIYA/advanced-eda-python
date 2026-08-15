# Permutation test for a difference in any statistic
# Appendix (python-recipes), listing lst:appD-permutation

def permutation_test(x, y, statistic=np.median, n_perm=5000):
    """No distributional assumption to violate: the null is built
    by shuffling the labels, so the test cannot be wrong about
    a sampling distribution it never claimed to know."""
    rng = np.random.default_rng(SEED)
    x, y = np.asarray(x), np.asarray(y)
    observed = statistic(x) - statistic(y)
    pooled, nx = np.concatenate([x, y]), len(x)
    diffs = np.empty(n_perm)
    for i in range(n_perm):
        perm = rng.permutation(pooled)
        diffs[i] = statistic(perm[:nx]) - statistic(perm[nx:])
    p = (np.abs(diffs) >= abs(observed)).mean()
    return {"observed": observed, "p_two_sided": p}

# permutation_test(a["value"], b["value"])  # a, b: readings per pen_id
