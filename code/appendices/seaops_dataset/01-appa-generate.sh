# Extracted from appendices/seaops-dataset.tex:11-16
# Label: lst:appA-generate
# Caption: Generating the dataset

git clone https://github.com/sureshHARDIYA/advanced-eda-python seaops
cd seaops
uv sync --frozen
uv run python code/seaops/generate.py
