# Extracted from chapters/5/chapter5.tex:210-238
# Label: lst:ch5-testing-mcar-assumption-you-can
# Caption: Testing the MCAR assumption you can actually test

import pandas as pd

def missingness_correlates(df: pd.DataFrame, target: str,
                           by: list[str]) -> pd.DataFrame:
    """Does missingness in `target` vary across observed variables?

    This cannot prove MCAR: it only rules it out. If the missing rate
    differs sharply across an observed variable, missingness is at
    best MAR, and you must condition on that variable or accept bias.
    """
    miss = df[target].isna()
    out = []
    for col in by:
        rates = miss.groupby(df[col], observed=True).mean()
        out.append({
            "variable": col,
            "min_rate": rates.min(),
            "max_rate": rates.max(),
            "spread": rates.max() - rates.min(),
        })
    return (pd.DataFrame(out)
              .sort_values("spread", ascending=False)
              .reset_index(drop=True))

print(missingness_correlates(
    readings, target="value", by=["site_id", "sensor", "quality_flag"]
))
