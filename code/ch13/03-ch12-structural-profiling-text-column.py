# Extracted from chapters/13/chapter13.tex:135-163
# Label: lst:ch12-structural-profiling-text-column
# Caption: Structural profiling of a text column

def text_profile(s: pd.Series, sample: int = 20_000) -> pd.Series:
    """Shape of a text column, before any semantic analysis.

    Length distribution, exact-duplicate rate, and character-class mix
    tell you whether this is prose, codes, or templates. Each demands
    a different approach, and embedding a template column mostly
    encodes the template.
    """
    x = s.dropna().astype("string")
    if len(x) > sample:
        x = x.sample(sample, random_state=SEED)
    length = x.str.len()

    return pd.Series({
        "n": len(x),
        "pct_empty_after_strip": round(100 * x.str.strip().eq("").mean(), 2),
        "len_p50": length.median(),
        "len_p95": length.quantile(0.95),
        "len_max": length.max(),
        "exact_duplicate_pct": round(100 * x.duplicated().mean(), 2),
        "pct_all_upper": round(100 * x.str.isupper().mean(), 2),
        "pct_has_digit": round(100 * x.str.contains(r"\d", regex=True).mean(), 2),
        "pct_leading_space": round(100 * x.str.startswith(" ").mean(), 2),
        "distinct_tokens": x.str.split().explode().nunique(),
    })

print(text_profile(mortality["note"]))
