# A gate that runs before any analysis touches the data
# Chapter 4, listing lst:ch4-gate-runs-before-any-analysis

import sys
import pandas as pd
import pandera.errors

def gate(path: str) -> pd.DataFrame:
    """Load, validate, and refuse to proceed on structural failure.

    Structural violations raise. Statistical ones warn and continue,
    because they need judgement a gate cannot supply. See the severity
    table earlier in this chapter.
    """
    try:
        df = load_readings(path)
    except pandera.errors.SchemaErrors as exc:
        print("CONTRACT VIOLATION - analysis stopped", file=sys.stderr)
        print(exc.failure_cases.head(20), file=sys.stderr)
        raise

    daily = df.groupby(df["ts_utc"].dt.date).size()
    low, high = 95_000, 130_000
    odd = daily[(daily < low) | (daily > high)]
    if len(odd):
        print(f"WARNING: {len(odd)} days outside the expected band:")
        print(odd.head())

    lag = pd.Timestamp.utcnow() - df["ts_utc"].max()
    if lag > pd.Timedelta("2h"):
        print(f"WARNING: newest row is {lag} old; pipeline may be stalled")

    return df
