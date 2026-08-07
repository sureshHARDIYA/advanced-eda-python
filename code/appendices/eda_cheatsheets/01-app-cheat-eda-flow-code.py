# Extracted from appendices/eda-cheatsheets.tex:34-48
# Label: lst:app-cheat-eda-flow-code
# Caption: Run the EDA flow as a visible checklist

eda_flow = [
    ("intake", "grain, owner, freshness"),
    ("structure", "keys, dtypes, missingness"),
    ("quality", "contracts, sentinels, duplicates"),
    ("distribution", "robust summaries, plots"),
    ("relationship", "segments before correlations"),
    ("time", "late data, partial periods"),
    ("feature", "availability at decision time"),
    ("report", "claims, limits, next action"),
]

for stage, output in eda_flow:
    print(f"{stage:12s} -> {output}")
