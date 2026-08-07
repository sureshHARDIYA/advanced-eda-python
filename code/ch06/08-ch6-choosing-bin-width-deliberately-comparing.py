# Extracted from chapters/6/chapter6.tex:483-506
# Label: lst:ch6-choosing-bin-width-deliberately-comparing
# Caption: Choosing bin width deliberately, and comparing rules

import numpy as np

def bin_widths(s: pd.Series) -> dict:
    """Scott and Freedman-Diaconis widths, plus resulting bin counts.

    When the two disagree substantially, the distribution has heavy
    tails or contamination: sd and IQR are telling different stories,
    which is the same signal as sd_to_mad above.
    """
    s = s.dropna()
    n = len(s)
    iqr = s.quantile(0.75) - s.quantile(0.25)
    fd = 2 * iqr / n ** (1 / 3)
    scott = 3.49 * s.std() / n ** (1 / 3)
    rng = s.max() - s.min()
    return {
        "fd_width": fd, "fd_bins": int(np.ceil(rng / fd)) if fd else None,
        "scott_width": scott,
        "scott_bins": int(np.ceil(rng / scott)) if scott else None,
    }

print(bin_widths(readings.query("sensor == 'oxygen'")["value"]))
