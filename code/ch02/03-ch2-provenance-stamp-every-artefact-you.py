# Extracted from chapters/2/chapter2.tex:189-225
# Label: lst:ch2-provenance-stamp-every-artefact-you
# Caption: A provenance stamp for every artefact you produce

import hashlib
import json
import subprocess
from pathlib import Path

def provenance(data_paths: list[str], seed: int) -> dict:
    """Capture the four reproducibility inputs as a dict.

    Attach this to every saved figure, table, or findings file. It costs
    microseconds and answers the question 'which run produced this?',
    which is otherwise unanswerable after about a fortnight.
    """
    def file_hash(p: str) -> str:
        h = hashlib.sha256()
        with open(p, "rb") as fh:
            for chunk in iter(lambda: fh.read(1 << 20), b""):
                h.update(chunk)
        return h.hexdigest()[:16]

    commit = subprocess.run(
        ["git", "rev-parse", "--short", "HEAD"],
        capture_output=True, text=True, check=False,
    ).stdout.strip() or "uncommitted"

    return {
        "data": {p: file_hash(p) for p in data_paths},
        "code_commit": commit,
        "env_lock": file_hash("uv.lock"),
        "seed": seed,
    }

Path("findings/2026-03-grain.json").write_text(
    json.dumps(provenance(["data/raw/readings.parquet"], seed=20260301),
               indent=2)
)
