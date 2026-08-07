# Extracted from chapters/1/chapter1.tex:918-922
# Label: lst:ch1-walk-generate
# Caption: Step 1: generate the dataset

git clone https://github.com/sureshHARDIYA/advanced-eda-python seaops
cd seaops && uv sync --frozen
uv run python code/seaops/generate.py
