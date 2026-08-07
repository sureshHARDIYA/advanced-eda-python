# Extracted from chapters/4/chapter4.tex:182-193
# Label: lst:ch4-validating-boundary-where-errors-are
# Caption: Validating at the boundary, where errors are cheapest

def load_readings(path: str) -> pd.DataFrame:
    """Load and validate. Nothing downstream sees unvalidated data.

    lazy=True collects every failure before raising rather than
    stopping at the first. When a contract breaks you want the whole
    list, not one item at a time across five re-runs.
    """
    df = pd.read_parquet(path)
    df["value"] = df["value"].mask(df["value"].isin(SENTINELS))
    return ReadingsSchema.validate(df, lazy=True)
