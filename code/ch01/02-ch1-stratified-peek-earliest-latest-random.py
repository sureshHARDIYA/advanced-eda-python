# Extracted from chapters/1/chapter1.tex:469-486
# Label: lst:ch1-stratified-peek-earliest-latest-random
# Caption: A stratified peek: earliest, latest, and random rows

def peek(df: pd.DataFrame, ts_col: str, n: int = 5) -> pd.DataFrame:
    """Rows from the start, end, and middle of a table's time range.

    Defects cluster at boundaries: the first days of a feed, the last
    days before a migration, the period around an outage. A uniform
    random sample will usually miss them.
    """
    ordered = df.sort_values(ts_col)
    return pd.concat([
        ordered.head(n).assign(_slice="earliest"),
        ordered.sample(n, random_state=0).assign(_slice="random"),
        ordered.tail(n).assign(_slice="latest"),
    ])

with pd.option_context("display.max_columns", None, "display.width", 200):
    print(peek(readings, "ts_utc"))
