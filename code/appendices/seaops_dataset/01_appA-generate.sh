# Generating the dataset
# Appendix (seaops-dataset), listing lst:appA-generate

git clone https://github.com/sureshHARDIYA/advanced-eda-python seaops
cd seaops
uv sync --frozen
uv run python code/seaops/generate.py
