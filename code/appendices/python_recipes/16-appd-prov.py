# Extracted from appendices/python-recipes.tex:241-255
# Label: lst:appD-prov
# Caption: Stamp every artefact with its four inputs

def provenance(data_paths, seed):
    """Data hashes, code commit, environment lock, and seed."""
    def h(p):
        d = hashlib.sha256()
        with open(p, "rb") as fh:
            for chunk in iter(lambda: fh.read(1 << 20), b""):
                d.update(chunk)
        return d.hexdigest()[:16]
    commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"],
                            capture_output=True, text=True,
                            check=False).stdout.strip() or "uncommitted"
    return {"data": {p: h(p) for p in data_paths}, "code_commit": commit,
            "env_lock": h("uv.lock"), "seed": seed}
