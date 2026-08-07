# Extracted from chapters/12/chapter12.tex:210-224
# Label: lst:ch11-encoding-cyclical-time-without-discontinuity
# Caption: Encoding cyclical time without a discontinuity

def cyclical_encode(s: pd.Series, period: float) -> pd.DataFrame:
    """Map a cyclical quantity onto a circle.

    Hour 23 and hour 0 are adjacent in reality and maximally distant
    as integers. Sine and cosine together preserve the adjacency; one
    alone is ambiguous, since sin(x) does not distinguish the two
    points on the circle sharing that value.
    """
    angle = 2 * np.pi * s / period
    return pd.DataFrame({f"{s.name}_sin": np.sin(angle),
                         f"{s.name}_cos": np.cos(angle)}, index=s.index)

hour_feats = cyclical_encode(readings["ts_utc"].dt.hour, period=24)
