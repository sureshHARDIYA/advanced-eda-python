# Extracted from chapters/13/chapter13.tex:294-316
# Label: lst:ch12-coordinate-validation-covering-common-failures
# Caption: Coordinate validation covering the common failures

def coordinate_check(df, lat="lat", lon="lon") -> pd.Series:
    """Screen for the five classic coordinate defects.

    Null Island deserves its own count rather than being folded into
    'out of range': (0,0) is a VALID coordinate, so no range check
    catches it, and it is overwhelmingly a defaulted missing value.
    """
    la, lo = df[lat], df[lon]
    rounded = la.round(2).astype(str) + "," + lo.round(2).astype(str)

    return pd.Series({
        "n": len(df),
        "null_island": int(((la == 0) & (lo == 0)).sum()),
        "lat_out_of_range": int((la.abs() > 90).sum()),
        "lon_out_of_range": int((lo.abs() > 180).sum()),
        "possible_axis_swap": int((la.abs() > 90) & (lo.abs() <= 90)).sum()
            if hasattr((la.abs() > 90) & (lo.abs() <= 90), "sum") else 0,
        "decimal_places_p50": int(la.astype(str).str.split(".").str[-1]
                                    .str.len().median()),
        "largest_duplicate_cluster": int(rounded.value_counts().iloc[0]),
    })
