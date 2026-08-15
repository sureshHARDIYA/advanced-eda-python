"""Data contracts and the gate that enforces them.

Chapter 4's argument in code: a contract states the structural promises a
table makes, a gate refuses to let analysis proceed when those promises are
broken, and the two are kept apart from the analysis itself so that neither
can be quietly edited to make a failure go away.

    from seaops.contracts import load_contract, gate

Structural failures raise. Statistical ones warn and continue, because they
need judgement a gate cannot supply.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pandas as pd

CONTRACT_DIR = Path(__file__).resolve().parent / "contracts"

# Shipped inline so the package works without a data directory. Anything
# here is a promise the pipeline makes; break one and the gate stops you.
BUILTIN_CONTRACTS: dict[str, dict] = {
    "readings": {
        "grain": ["pen_id", "sensor", "sensor_serial", "ts_utc"],
        "columns": {
            "site_id": {"dtype": "object", "nullable": False},
            "pen_id": {"dtype": "object", "nullable": False},
            "sensor": {"dtype": "object", "nullable": False,
                       "isin": ["temperature", "oxygen", "salinity"]},
            "sensor_serial": {"dtype": "object", "nullable": False},
            "ts_utc": {"dtype": "datetime64[ns, UTC]", "nullable": False},
            "value": {"dtype": "float64", "nullable": True},
        },
        # Deliberately no lower bound on `value`: the -9999 sentinel must be
        # observed and counted before it is masked. The physical range check
        # belongs after sentinel handling.
        "daily_rows": [95_000, 130_000],
    },
    "feed_events": {
        "grain": ["pen_id", "ts_utc"],
        "columns": {
            "pen_id": {"dtype": "object", "nullable": False},
            "site_id": {"dtype": "object", "nullable": False},
            "ts_utc": {"dtype": "datetime64[ns, UTC]", "nullable": False},
            "qty": {"dtype": "float64", "nullable": False, "ge": 0},
            "unit": {"dtype": "object", "nullable": False,
                     "isin": ["kg", "g"]},
        },
    },
}


def load_contract(name: str) -> dict:
    """Return the contract for a table, from disk if present, else built in.

    Keeping contracts as data rather than code is what lets a reviewer diff
    them across releases and ask why a promise was weakened.
    """
    path = CONTRACT_DIR / f"{name}.json"
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    if name in BUILTIN_CONTRACTS:
        return BUILTIN_CONTRACTS[name]
    raise KeyError(f"no contract for {name!r}; "
                   f"known: {sorted(BUILTIN_CONTRACTS)}")


def validate(df: pd.DataFrame, contract: dict, name: str = "table") -> list[str]:
    """Check a frame against a contract. Returns structural failure messages."""
    failures: list[str] = []

    missing = set(contract.get("columns", {})) - set(df.columns)
    if missing:
        failures.append(f"{name}: missing columns {sorted(missing)}")

    for col, spec in contract.get("columns", {}).items():
        if col not in df.columns:
            continue
        if not spec.get("nullable", True) and df[col].isna().any():
            n = int(df[col].isna().sum())
            failures.append(f"{name}.{col}: {n:,} nulls in a non-nullable column")
        if "isin" in spec:
            bad = set(df[col].dropna().unique()) - set(spec["isin"])
            if bad:
                failures.append(f"{name}.{col}: unexpected values {sorted(bad)}")
        if "ge" in spec and (df[col].dropna() < spec["ge"]).any():
            failures.append(f"{name}.{col}: values below {spec['ge']}")

    grain = contract.get("grain")
    if grain and set(grain) <= set(df.columns):
        dupes = int(df.duplicated(grain).sum())
        if dupes:
            failures.append(f"{name}: {dupes:,} rows violate the grain {grain}")

    return failures


def gate(source, name: str | None = None) -> pd.DataFrame:
    """Load, validate, and refuse to proceed on structural failure.

    `source` is a path to a Parquet/CSV file or an already-loaded DataFrame.
    The table name is inferred from the filename when not given.

    Structural violations raise. Statistical ones -- an unusual daily row
    count, a stale newest row -- warn and continue, because a gate cannot
    supply the judgement those need. See the severity table in Chapter 4.
    """
    if isinstance(source, pd.DataFrame):
        df = source
        name = name or "table"
    else:
        path = Path(source)
        name = name or path.stem
        df = (pd.read_parquet(path) if path.suffix == ".parquet"
              else pd.read_csv(path))

    contract = load_contract(name)
    failures = validate(df, contract, name)
    if failures:
        print("CONTRACT VIOLATION - analysis stopped", file=sys.stderr)
        for line in failures:
            print(f"  {line}", file=sys.stderr)
        raise ValueError(f"{len(failures)} contract violation(s) in {name}")

    band = contract.get("daily_rows")
    if band and "ts_utc" in df.columns:
        daily = df.groupby(df["ts_utc"].dt.date).size()
        odd = daily[(daily < band[0]) | (daily > band[1])]
        if len(odd):
            print(f"WARNING: {len(odd)} days outside the expected band "
                  f"{band[0]:,}-{band[1]:,}")
            print(odd.head())

    return df
