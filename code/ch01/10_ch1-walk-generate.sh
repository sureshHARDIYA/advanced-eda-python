# Step 1: generate the dataset
# Chapter 1, listing lst:ch1-walk-generate

git clone https://github.com/sureshHARDIYA/advanced-eda-python seaops
cd seaops && uv sync --frozen
uv run python code/seaops/generate.py
