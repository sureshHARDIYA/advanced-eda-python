# Extracted from chapters/4/chapter4.tex:404-430
# Label: lst:ch4-completeness-against-expected-calendar-entity
# Caption: Completeness against an expected calendar and entity list

import pandas as pd

def completeness(df: pd.DataFrame, entity: str, ts: str,
                 freq: str = "D") -> pd.DataFrame:
    """Expected entity-period pairs that carry no rows.

    Builds the cross product of entities and periods, then reports the
    gaps. This is the only reliable way to see an outage: the rows are
    simply not there, so no aggregate over the data can reveal them.
    """
    periods = pd.date_range(df[ts].min(), df[ts].max(), freq=freq)
    entities = df[entity].dropna().unique()
    expected = pd.MultiIndex.from_product(
        [entities, periods], names=[entity, "period"]
    )
    actual = (
        df.assign(period=df[ts].dt.floor(freq))
          .set_index([entity, "period"]).index.unique()
    )
    missing = expected.difference(actual)
    return pd.DataFrame(index=missing).reset_index()

gaps = completeness(readings, entity="pen_id", ts="ts_utc")
print(f"missing pen-days: {len(gaps):,}")
print(gaps.groupby("pen_id").size().sort_values(ascending=False).head())
