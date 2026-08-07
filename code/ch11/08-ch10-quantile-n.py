# Extracted from chapters/11/chapter11.tex:416-432
# Label: lst:ch10-quantile-n
# Caption: Is this quantile supported by enough data?

def quantile_support(s, q, min_tail=30):
    # How many observations actually support a quantile estimate.
    # Rule of thumb: at least 30 observations beyond the quantile
    # before reporting it, and at least 100 before writing it into a
    # contract as a threshold.
    s = s.dropna()
    n = len(s)
    tail_n = int(round(n * min(q, 1 - q)))
    return {
        "n": n, "quantile": q, "tail_observations": tail_n,
        "adequate": tail_n >= min_tail,
        "n_needed": int(np.ceil(min_tail / min(q, 1 - q))),
    }

print(quantile_support(site_month_values, 0.99))
