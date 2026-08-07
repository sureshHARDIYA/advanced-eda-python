# Extracted from chapters/5/chapter5.tex:96-126
# Label: lst:ch5-ledger-entry-per-operation-written
# Caption: A ledger entry per operation, written to findings/

import json
from datetime import datetime, timezone
from pathlib import Path

def log_cleaning(op: str, affected: int, total: int,
                 reason: str, reversible: bool) -> None:
    """Append one line to the cleaning ledger.

    Written as JSON Lines so it can be read as a dataframe later and
    diffed between runs. A sudden change in affected counts is often
    the first sign of upstream breakage.
    """
    entry = {
        "ts": datetime.now(timezone.utc).isoformat(),
        "operation": op,
        "rows_affected": affected,
        "pct_affected": round(100 * affected / total, 3),
        "reason": reason,
        "reversible": reversible,
    }
    with open("findings/cleaning-ledger.jsonl", "a") as fh:
        fh.write(json.dumps(entry) + "\n")

log_cleaning(
    op="mask_sentinels",
    affected=41_233, total=39_812_004,
    reason="contracts/readings.yaml: -9999 is a failed read, not a value",
    reversible=True,
)
