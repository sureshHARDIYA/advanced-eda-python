# Restoring the exact environment elsewhere
# Chapter 2, listing lst:ch2-restoring-exact-environment-elsewhere

# --frozen refuses to update the lockfile. If the lock cannot be
# satisfied, that is a fact you want as an error, not a silent
# resolution to something newer.
uv sync --frozen
