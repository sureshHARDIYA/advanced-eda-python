# Extracted from chapters/18/chapter18.tex:59-88
# Label: lst:ch18-manifest
# Caption: Writing the capstone manifest

from pathlib import Path
import hashlib
import json
import subprocess

RAW = Path("data/raw")
OUT = Path("reports/ch18")
OUT.mkdir(parents=True, exist_ok=True)

def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

manifest = {
    "seed": 20260301,
    "code_commit": subprocess.check_output(
        ["git", "rev-parse", "HEAD"], text=True
    ).strip(),
    "raw_files": {p.name: sha256(p) for p in sorted(RAW.glob("*"))},
}

(OUT / "00_manifest.json").write_text(
    json.dumps(manifest, indent=2) + "\n",
    encoding="utf-8",
)
