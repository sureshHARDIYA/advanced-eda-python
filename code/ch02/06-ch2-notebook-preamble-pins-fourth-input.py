# Extracted from chapters/2/chapter2.tex:314-332
# Label: lst:ch2-notebook-preamble-pins-fourth-input
# Caption: A notebook preamble that pins the fourth input

# Cell 1 of every notebook. Deterministic, explicit, and short enough
# that people actually paste it.
import random
import numpy as np
import pandas as pd

SEED = 20260301
random.seed(SEED)
np.random.seed(SEED)

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)
# Show enough rows to spot a pattern, few enough to stay readable.
pd.set_option("display.max_rows", 60)

from seaops.profile import profile          # tested code, imported
from seaops.contracts import load_contract  # not redefined here
