.PHONY: setup profile test findings clean

setup:                    # H_env: exact, from the lockfile
	uv sync --frozen

profile: setup            # regenerate the intake profile
	uv run python -m seaops.profile data/raw/readings.parquet \
		> findings/profile-$(shell date +%F).txt

test: setup               # the assumptions that must not break
	uv run pytest -q

findings: test            # never publish findings from a failing repo
	uv run jupyter nbconvert --execute --to html \
		notebooks/01-intake.ipynb --output-dir reports/
