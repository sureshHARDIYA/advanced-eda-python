# Extracted from chapters/3/chapter3.tex:392-412
# Label: lst:ch3-deterministic-session-preamble
# Caption: A deterministic session preamble

import random
import numpy as np
import pandas as pd

SEED = 20260301
random.seed(SEED)
np.random.seed(SEED)

# Fail loudly rather than silently truncating displayed evidence.
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)

# Chapter 1: object dtype is now a finding, not a default.
def assert_no_object_columns(df: pd.DataFrame) -> None:
    offenders = [c for c in df.columns if df[c].dtype == "object"]
    if offenders:
        raise TypeError(
            f"object-dtype columns need investigation: {offenders}"
        )
