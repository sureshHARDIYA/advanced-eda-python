# Extracted from chapters/15/chapter15.tex:112-150
# Label: lst:ch14-profile-diff
# Caption: Diffing two profiles with a materiality threshold

def profile_diff(old: dict, new: dict, pct_threshold: float = 5.0):
    """Report changes above a threshold, ignoring the rest.

    A threshold is essential. Quantiles move slightly every day, and a
    diff that reports every movement is a diff nobody reads. Five
    percent is a starting point; tune it until the output is short
    enough to read in full.
    """
    changes = []
    if old["rows"]:
        drow = 100 * (new["rows"] - old["rows"]) / old["rows"]
        if abs(drow) >= pct_threshold:
            changes.append({"item": "rows", "old": old["rows"],
                            "new": new["rows"], "pct": round(drow, 2)})

    for col, stats in new["columns"].items():
        if col not in old["columns"]:
            changes.append({"item": f"{col}", "old": None, "new": "ADDED"})
            continue
        prev = old["columns"][col]
        if prev["dtype"] != stats["dtype"]:
            changes.append({"item": f"{col}.dtype", "old": prev["dtype"],
                            "new": stats["dtype"], "pct": None})
        for k, v in stats.items():
            if not isinstance(v, (int, float)) or k not in prev:
                continue
            base = prev[k]
            if isinstance(base, (int, float)) and base:
                pct = 100 * (v - base) / abs(base)
                if abs(pct) >= pct_threshold:
                    changes.append({"item": f"{col}.{k}", "old": base,
                                    "new": v, "pct": round(pct, 2)})

    for col in old["columns"]:
        if col not in new["columns"]:
            changes.append({"item": col, "old": "PRESENT", "new": "REMOVED"})
    return pd.DataFrame(changes)
