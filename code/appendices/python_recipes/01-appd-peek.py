# Extracted from appendices/python-recipes.tex:16-25
# Label: lst:appD-peek
# Caption: Stratified peek: boundaries are where defects live

def peek(df, ts_col, n=5):
    """Rows from the start, end, and middle of a table's time range."""
    ordered = df.sort_values(ts_col)
    return pd.concat([
        ordered.head(n).assign(_slice="earliest"),
        ordered.sample(n, random_state=SEED).assign(_slice="random"),
        ordered.tail(n).assign(_slice="latest"),
    ])
