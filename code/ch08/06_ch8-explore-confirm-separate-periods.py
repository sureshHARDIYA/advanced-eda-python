# Explore and confirm on separate periods
# Chapter 8, listing lst:ch8-explore-confirm-separate-periods

def explore_confirm_split(df, ts, cutoff):
    """Temporal split: find on the earlier period, confirm on the later.

    Temporal rather than random, because operational data has regime
    changes and a random split hides them. Surviving a temporal split
    is meaningfully stronger evidence.
    """
    explore = df[df[ts] < cutoff]
    confirm = df[df[ts] >= cutoff]
    return explore, confirm

explore, confirm = explore_confirm_split(
    readings_wide, "ts_utc", pd.Timestamp("2025-07-01")
)

for name, part in [("explore", explore), ("confirm", confirm)]:
    r = association(part, "feed_kg", "growth_rate")
    print(f"{name:>8}: spearman={r['spearman']:.3f}  n={int(r['n']):,}")
