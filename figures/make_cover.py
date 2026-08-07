"""Render the book cover.

Front cover at 6x9in (standard trade paperback / KDP), 300 dpi, plus a
Kindle-friendly 1600x2560 PNG.

The design carries the book's argument: a scatter of readings where a handful of
sentinel values sit far below the cloud, dragging the mean line away from the
median. Anyone who has met that problem recognises it immediately, and anyone
who has not is being told what the book is about.

    python code/figures/make_cover.py
"""

from __future__ import annotations

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle

OUT = Path(__file__).resolve().parents[2] / "Pictures" / "cover"
OUT.mkdir(parents=True, exist_ok=True)

# Deep navy, warm accent. Prints legibly and survives a greyscale thumbnail.
NAVY = "#0b1f2c"
DEEP = "#123047"
ACCENT = "#e08a3c"
PALE = "#e8eef2"
MUTED = "#6f8ba0"

TITLE = "Trust No\nColumn"
SUBTITLE = "Advanced Exploratory Data Analysis\nwith Python and AI Agents"
TAGLINE = "Finding the truth in messy production data"
BADGE = "AI-assisted workflows in every chapter"
AUTHOR = "Suresh Kumar Mukhiya, PhD"


def draw_cover(width_in=6.0, height_in=9.0, dpi=300, filename="cover-front"):
    fig = plt.figure(figsize=(width_in, height_in), dpi=dpi)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
    ax.add_patch(Rectangle((0, 0), 1, 1, color=NAVY, zorder=0))

    # --- the data illustration -------------------------------------------
    # The gap between the two lines has to be VISIBLE at thumbnail size, and
    # it is real arithmetic rather than an artistic liberty: 40 good readings
    # plus 8 sentinels moves the mean measurably while the median holds. Try it
    # with 260 points and the lines coincide, which is why the first draft of
    # this cover said nothing at all.
    rng = np.random.default_rng(20260301)
    n = 40
    x = rng.uniform(0.16, 0.84, n)
    y = 0.600 + rng.normal(0, 0.024, n)

    xs = rng.uniform(0.20, 0.80, 8)
    ys = 0.360 + rng.normal(0, 0.009, 8)

    band = plt.Rectangle((0.10, 0.322), 0.80, 0.328, color=DEEP, zorder=1)
    ax.add_patch(band)

    ax.scatter(x, y, s=13, color=MUTED, alpha=0.9, linewidths=0, zorder=2)
    ax.scatter(xs, ys, s=44, color=ACCENT, zorder=4,
               edgecolors=NAVY, linewidths=0.8)

    allv = np.concatenate([y, ys])
    median_y, mean_y = float(np.median(allv)), float(np.mean(allv))

    ax.plot([0.10, 0.90], [median_y, median_y], color=PALE, lw=2.0, zorder=3)
    ax.plot([0.10, 0.90], [mean_y, mean_y], color=ACCENT, lw=2.0,
            ls=(0, (5, 3)), zorder=3)

    ax.text(0.125, median_y + 0.012, "median", color=PALE, fontsize=8,
            va="bottom", ha="left", zorder=5)
    ax.text(0.125, mean_y - 0.013, "mean", color=ACCENT, fontsize=8,
            va="top", ha="left", zorder=5)

    # Gap marker on the right, clear of the axis labels on the left.
    ax.annotate("", xy=(0.872, mean_y), xytext=(0.872, median_y),
                arrowprops=dict(arrowstyle="<->", color=ACCENT, lw=1.2),
                zorder=5)
    ax.text(0.872, mean_y - 0.028, "eight bad values\nmoved this",
            color=ACCENT, fontsize=7.2, ha="right", va="top", zorder=5,
            linespacing=1.35)

    # --- type -------------------------------------------------------------
    ax.text(0.5, 0.855, TITLE, color="white", fontsize=46, fontweight="bold",
            ha="center", va="center", linespacing=0.95,
            family="DejaVu Sans", zorder=6)

    ax.plot([0.30, 0.70], [0.735, 0.735], color=ACCENT, lw=2.2, zorder=6)

    ax.text(0.5, 0.697, SUBTITLE, color=PALE, fontsize=12.5,
            ha="center", va="center", linespacing=1.4, zorder=6)

    ax.text(0.5, 0.252, TAGLINE, color=MUTED, fontsize=9.5, style="italic",
            ha="center", va="center", zorder=6)

    # Badge: the differentiator most buyers are scanning for.
    badge_w, badge_h = 0.62, 0.045
    ax.add_patch(Rectangle((0.5 - badge_w / 2, 0.172), badge_w, badge_h,
                           facecolor=ACCENT, edgecolor="none", zorder=6))
    ax.text(0.5, 0.1945, BADGE, color=NAVY, fontsize=9.2,
            fontweight="bold", ha="center", va="center", zorder=7)

    ax.text(0.5, 0.085, AUTHOR, color="white", fontsize=13.5,
            ha="center", va="center", zorder=6)

    ax.add_patch(Rectangle((0, 0), 1, 0.020, color=ACCENT, zorder=6))

    for ext in ("pdf", "png"):
        fig.savefig(OUT / f"{filename}.{ext}", dpi=dpi,
                    facecolor=NAVY, edgecolor="none")
    plt.close(fig)
    print(f"  wrote {filename}.pdf and .png ({width_in}x{height_in}in @ {dpi})")


def draw_kindle():
    # KDP recommends 1600x2560 (1.6 ratio) for the ebook cover.
    draw_cover(width_in=1600 / 200, height_in=2560 / 200, dpi=200,
               filename="cover-kindle")


if __name__ == "__main__":
    print("rendering cover:")
    draw_cover()
    draw_kindle()
    print(f"\noutput in {OUT}")
