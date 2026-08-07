# Extracted from chapters/2/chapter2.tex:258-282
# Label: lst:ch2-manifest-makes-extract-drift-visible
# Caption: A manifest that makes extract drift visible

import pandas as pd

def manifest(raw_dir: str = "data/raw") -> pd.DataFrame:
    """One row per raw file: size, hash, row count, time range.

    Run after every extract. Diffing two manifests answers 'what
    changed upstream?' before you spend a morning on a discrepancy
    that turns out to be a backfill.
    """
    from pathlib import Path
    rows = []
    for p in sorted(Path(raw_dir).glob("*.parquet")):
        df = pd.read_parquet(p, columns=["ts_utc"])
        rows.append({
            "file": p.name,
            "bytes": p.stat().st_size,
            "rows": len(df),
            "ts_min": df["ts_utc"].min(),
            "ts_max": df["ts_utc"].max(),
        })
    return pd.DataFrame(rows)

print(manifest())
