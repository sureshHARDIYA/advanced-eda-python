# Extracted from chapters/1/chapter1.tex:686-707
# Label: lst:ch1-encoding-scale-as-types-so
# Caption: Encoding scale as types so the computer enforces it

import pandas as pd

# An ordered categorical makes the ordering explicit and available,
# while still refusing to compute a mean.
quality = pd.CategoricalDtype(
    categories=["bad", "suspect", "good"], ordered=True
)

readings = readings.astype({
    "site_id": "category",     # nominal
    "sensor": "category",      # nominal
    "quality_flag": quality,   # ordinal
})

print(readings["quality_flag"].median())   # meaningful

try:
    readings["quality_flag"].mean()        # meaningless
except TypeError as exc:
    print(f"correctly refused: {exc}")
