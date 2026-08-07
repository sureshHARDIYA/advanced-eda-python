# Extracted from chapters/7/chapter7.tex:210-233
# Label: lst:ch7-missingness-matrix-over-time-segment
# Caption: A missingness matrix over time and segment

import numpy as np
import matplotlib.pyplot as plt

def missingness_matrix(df, value, entity, ts, freq="D"):
    """Fraction missing per entity per period, as an image.

    Blocks of solid colour are outages. Vertical stripes are
    system-wide incidents. Horizontal stripes are one broken sensor.
    The pattern names the cause before you have run a single query.
    """
    m = (df.assign(_miss=df[value].isna(), _p=df[ts].dt.floor(freq))
           .groupby([entity, "_p"], observed=True)["_miss"].mean()
           .unstack(fill_value=np.nan))
    fig, ax = plt.subplots(figsize=(11, 5))
    im = ax.imshow(m.to_numpy(), aspect="auto", cmap="magma_r",
                   vmin=0, vmax=1, interpolation="nearest")
    ax.set_xlabel("period")
    ax.set_ylabel(entity)
    fig.colorbar(im, ax=ax, label="fraction missing")
    return m

m = missingness_matrix(readings, "value", "pen_id", "ts_utc")
