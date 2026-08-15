# Missingness matrix by pen and day
# Appendix (exercise-solutions), listing lst:appE-missingness-matrix

import matplotlib.pyplot as plt
import pandas as pd

def missingness_matrix(readings: pd.DataFrame):
    """Pen-by-day presence as an image. Vertical bands are fleet
    events, horizontal bands are one pen, rectangles are a site."""
    counts = (readings
              .assign(date=readings["ts_utc"].dt.normalize())
              .pivot_table(index="pen_id", columns="date",
                           values="value", aggfunc="size")
              .fillna(0))

    fig, ax = plt.subplots(figsize=(11, 6))
    ax.imshow(counts.to_numpy() > 0, aspect="auto",
              interpolation="nearest", cmap="Greys_r")
    ax.set_xlabel("day"); ax.set_ylabel("pen")
    ax.set_title("A solid dark rectangle is one site, silent")
    return counts

counts = missingness_matrix(readings)
gaps = counts.eq(0)               # confirm the band's boundaries
run = gaps.all(axis=0) | gaps.sum(axis=0).gt(gaps.shape[0] * 0.1)
print(counts.columns[run])        # the outage dates, exactly
