"""Render every figure in the book from the seaops data.

Deterministic: same seed, same figures. Run with

    python code/figures/make_figures.py

Output goes to Pictures/generated/*.pdf as vector graphics, so they stay sharp
at any print size and keep the file small.
"""

from __future__ import annotations

import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from seaops.generate import generate, DEFECTS, SEED  # noqa: E402

OUT = Path(__file__).resolve().parents[1] / "Pictures" / "generated"
OUT.mkdir(parents=True, exist_ok=True)

# A restrained palette that survives greyscale printing, per Chapter 7.
INK = "#1f2a33"
BLUE = "#31688e"
TEAL = "#35978f"
RED = "#c1483a"
GREY = "#9aa5ad"

plt.rcParams.update({
    "figure.dpi": 110,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "savefig.bbox": "tight",
    "font.size": 9,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "grid.alpha": 0.25,
    "grid.linewidth": 0.5,
    "axes.titlesize": 10,
    "axes.titleweight": "bold",
    "legend.frameon": False,
})


def save(fig, name: str) -> None:
    path = OUT / f"{name}.pdf"
    fig.savefig(path)
    plt.close(fig)
    print(f"  wrote {path.relative_to(OUT.parents[1])}")


def ecdf(x: np.ndarray):
    x = np.sort(np.asarray(x)[~np.isnan(np.asarray(x))])
    return x, np.arange(1, len(x) + 1) / len(x)


# ---------------------------------------------------------------- chapter 1
def fig_sentinel_damage(t):
    """What a sentinel does to a mean but not to a median."""
    r = t["readings"].query("sensor == 'oxygen'")
    by_site = r.groupby("site_id", observed=True)["value"]
    raw_mean = by_site.mean()
    masked = r.assign(v=r["value"].mask(r["value"] <= -999))
    clean_mean = masked.groupby("site_id", observed=True)["v"].mean()
    clean_med = masked.groupby("site_id", observed=True)["v"].median()

    idx = np.arange(len(raw_mean))
    fig, ax = plt.subplots(figsize=(6.4, 3.0))
    ax.plot(idx, clean_mean.to_numpy(), "o", color=BLUE, label="mean, sentinels masked")
    ax.plot(idx, clean_med.to_numpy(), "s", color=TEAL, ms=5, label="median, sentinels masked")
    ax.plot(idx, raw_mean.to_numpy(), "v", color=RED, label="mean, sentinels included")
    ax.set_xticks(idx)
    ax.set_xticklabels(raw_mean.index, rotation=30, ha="right")
    ax.set_ylabel("dissolved oxygen (mg/L)")
    ax.set_title("One sentinel value relocates the mean; the median is unmoved")
    ax.legend(loc="lower left", fontsize=8)
    save(fig, "ch01-sentinel-damage")


def fig_missingness_by_site(t):
    r = t["readings"]
    rate = (r.assign(miss=r["value"].le(-999))
              .groupby("site_id", observed=True)["miss"].mean() * 100)
    rate = rate.sort_values()
    fig, ax = plt.subplots(figsize=(6.0, 2.8))
    ax.barh(range(len(rate)), rate.to_numpy(), color=BLUE, height=0.6)
    ax.set_yticks(range(len(rate)))
    ax.set_yticklabels(rate.index)
    ax.set_xlabel("% of readings that are sentinel values")
    ax.set_title("Missingness is never uniform: it maps your systems")
    for i, v in enumerate(rate.to_numpy()):
        ax.text(v + 0.05, i, f"{v:.2f}%", va="center", fontsize=8, color=INK)
    save(fig, "ch01-missingness-by-site")


# ---------------------------------------------------------------- chapter 6
def fig_breakdown_point(t):
    """Empirical breakdown: contaminate a sample and watch each estimator."""
    rng = np.random.default_rng(SEED)
    base = rng.normal(8.6, 0.5, 2000)
    fracs = np.linspace(0, 0.45, 40)
    means, medians = [], []
    for f in fracs:
        x = base.copy()
        k = int(f * len(x))
        if k:
            x[:k] = -9999.0
        means.append(x.mean())
        medians.append(np.median(x))

    fig, ax = plt.subplots(figsize=(6.4, 3.0))
    ax.plot(fracs * 100, means, color=RED, label="mean")
    ax.plot(fracs * 100, medians, color=TEAL, label="median")
    ax.axhline(8.6, color=GREY, ls=":", lw=1, label="true value")
    ax.set_xlabel("% of observations replaced by $-9999$")
    ax.set_ylabel("estimate")
    ax.set_title("Breakdown point: the mean fails immediately, the median at 50%")
    ax.legend(fontsize=8)
    save(fig, "ch06-breakdown-point")


def fig_bimodal_pen(t):
    """The refitted pen: two sensors, one column, two modes."""
    r = t["readings"].query("sensor == 'temperature' and value > -999")
    # One month only: the annual swing is larger than the sensor offset, so
    # pooling the year hides exactly the structure this figure is about.
    month = r[r["ts_utc"].dt.to_period("M").astype(str) == "2025-07"]
    refit = month[month["pen_id"] == "NO-TR-P01"]
    normal = month[month["pen_id"] == "NO-TR-P05"]

    fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.9), sharey=True)
    for ax, (d, name) in zip(axes, [(normal, "NO-TR-P05 (single sensor)"),
                                    (refit, "NO-TR-P01 (refitted, two sensors)")]):
        x, y = ecdf(d["value"].to_numpy())
        ax.step(x, y, where="post", color=BLUE, lw=1.4)
        ax.set_title(name, fontsize=9)
        ax.set_xlabel("temperature ($^\\circ$C)")
    axes[0].set_ylabel("cumulative proportion")
    mid = refit["value"].median()
    axes[1].annotate("flat stretch =\ngap between modes",
                     xy=(mid, 0.5), xytext=(mid + 1.2, 0.22), fontsize=8,
                     color=RED,
                     arrowprops=dict(arrowstyle="->", color=RED, lw=0.8))
    fig.suptitle("A grain defect is visible in the distribution (July 2025)", y=1.02,
                 fontsize=10, fontweight="bold")
    save(fig, "ch06-bimodal-pen")


def fig_bin_width(t):
    r = t["readings"].query("sensor == 'oxygen' and value > -999")["value"]
    x = r.sample(20000, random_state=SEED).to_numpy()
    n = len(x)
    iqr = np.subtract(*np.percentile(x, [75, 25]))
    fd = 2 * iqr / n ** (1 / 3)
    widths = [("half FD", fd / 2), ("Freedman-Diaconis", fd), ("4x FD", fd * 4)]

    fig, axes = plt.subplots(1, 3, figsize=(8.4, 2.6), sharey=True)
    for ax, (label, w) in zip(axes, widths):
        bins = max(int((x.max() - x.min()) / w), 3)
        ax.hist(x, bins=bins, color=BLUE, edgecolor="white", linewidth=0.3)
        ax.set_title(f"{label}\n({bins} bins)", fontsize=8.5)
        ax.set_xlabel("oxygen (mg/L)")
    axes[0].set_ylabel("count")
    fig.suptitle("Bin width is a modelling choice, not a default",
                 y=1.04, fontsize=10, fontweight="bold")
    save(fig, "ch06-bin-width")


# ---------------------------------------------------------------- chapter 7
def fig_encoding_ranking(t):
    """The same comparison at encoding ranks 1, 3 and 6."""
    r = t["readings"].query("sensor == 'oxygen' and value > -999")
    med = r.groupby("site_id", observed=True)["value"].median().sort_values()

    fig, axes = plt.subplots(1, 3, figsize=(8.6, 2.9))
    axes[0].plot(med.to_numpy(), range(len(med)), "o", color=BLUE)
    axes[0].set_yticks(range(len(med)))
    axes[0].set_yticklabels(med.index, fontsize=7.5)
    axes[0].set_title("Rank 1: position")

    axes[1].barh(range(len(med)), med.to_numpy(), color=BLUE, height=0.6)
    axes[1].set_xlim(0, med.max() * 1.05)
    axes[1].set_yticks(range(len(med)))
    axes[1].set_yticklabels(med.index, fontsize=7.5)
    axes[1].set_title("Rank 3: length (zero-based)")

    im = axes[2].imshow(med.to_numpy().reshape(-1, 1), aspect="auto",
                        cmap="viridis")
    axes[2].set_yticks(range(len(med)))
    axes[2].set_yticklabels(med.index, fontsize=7.5)
    axes[2].set_xticks([])
    axes[2].set_title("Rank 6: colour saturation")
    axes[2].grid(False)
    fig.colorbar(im, ax=axes[2], fraction=0.12)
    save(fig, "ch07-encoding-ranking")


def fig_missingness_matrix(t):
    r = t["readings"]
    m = (r.assign(miss=r["value"].le(-999) | r["value"].isna(),
                  day=r["ts_utc"].dt.floor("D"))
           .groupby(["pen_id", "day"], observed=True)["miss"].mean()
           .unstack())
    # Reindex to the full calendar so the outage shows as absent, not squeezed.
    full = pd.date_range(m.columns.min(), m.columns.max(), freq="D", tz="UTC")
    m = m.reindex(columns=full)

    fig, ax = plt.subplots(figsize=(7.6, 3.4))
    im = ax.imshow(m.to_numpy(), aspect="auto", cmap="magma_r",
                   vmin=0, vmax=0.3, interpolation="nearest")
    ax.set_ylabel("pen")
    ax.set_xlabel("day")
    ax.set_yticks([])
    step = max(len(m.columns) // 6, 1)
    ax.set_xticks(range(0, len(m.columns), step))
    ax.set_xticklabels([d.strftime("%Y-%m") for d in m.columns[::step]],
                       fontsize=7.5)
    ax.grid(False)
    ax.set_title("Solid blocks are outages; speckle is transmission loss")
    fig.colorbar(im, ax=ax, label="fraction missing", fraction=0.03)
    save(fig, "ch07-missingness-matrix")


def fig_overplotting(t):
    r = t["readings"].query("value > -999")
    wide = (r.pivot_table(index=["pen_id", "ts_utc"], columns="sensor",
                          values="value", aggfunc="first")
              .dropna(subset=["temperature", "oxygen"]))
    x = wide["temperature"].to_numpy()
    y = wide["oxygen"].to_numpy()

    fig, axes = plt.subplots(2, 2, figsize=(7.6, 5.4))
    axes[0, 0].scatter(x, y, s=2, alpha=0.02, color=BLUE, linewidths=0)
    axes[0, 0].set_title("alpha 0.02", fontsize=9)
    axes[0, 1].hexbin(x, y, gridsize=55, cmap="viridis", mincnt=1)
    axes[0, 1].set_title("hexbin (loses individual points)", fontsize=9)
    rng = np.random.default_rng(SEED)
    pick = rng.choice(len(x), size=min(6000, len(x)), replace=False)
    axes[1, 0].scatter(x[pick], y[pick], s=5, alpha=0.35, color=BLUE, linewidths=0)
    axes[1, 0].set_title(f"sample n={len(pick):,} (rare events vanish)", fontsize=9)
    axes[1, 1].hexbin(x, y, gridsize=55, cmap="Greys", mincnt=1)
    thr = np.quantile(y, 0.999)
    axes[1, 1].scatter(x[y >= thr], y[y >= thr], s=7, color=RED)
    axes[1, 1].set_title("density + explicit tail", fontsize=9)
    for ax in axes.ravel():
        ax.set_xlabel("temperature ($^\\circ$C)", fontsize=8)
        ax.set_ylabel("oxygen (mg/L)", fontsize=8)
    fig.suptitle("Every remedy for overplotting hides something different",
                 y=1.01, fontsize=10, fontweight="bold")
    save(fig, "ch07-overplotting")


def fig_annotated_series(t):
    f = t["feed_events"]
    daily = f.set_index("ts_utc")["qty"].resample("D").sum() / 1000
    fig, ax = plt.subplots(figsize=(7.6, 3.0))
    ax.plot(daily.index, daily.to_numpy(), lw=0.9, color=BLUE)
    cut = pd.Timestamp("2025-02-14", tz="UTC")
    ax.axvline(cut, color=RED, ls="--", lw=1)
    ax.annotate("units g $\\rightarrow$ kg\n(uncorrected)",
                xy=(cut, daily.max() * 0.75), fontsize=8, color=RED)
    tail = daily.index.max() - pd.Timedelta("3D")
    ax.axvspan(tail, daily.index.max(), color=GREY, alpha=0.35)
    ax.annotate("incomplete\n(late sync)", xy=(tail, daily.max() * 0.35),
                fontsize=8, color=INK, ha="right")
    ax.set_ylabel("daily feed (tonnes, as recorded)")
    ax.set_title("Annotation prevents two specific wrong conclusions")
    save(fig, "ch07-annotated-series")


# ---------------------------------------------------------------- chapter 9
def fig_completeness_curve(t):
    f = t["feed_events"].copy()
    f["lag_days"] = (f["ingested_at"] - f["ts_utc"]).dt.total_seconds() / 86400
    f["period"] = f["ts_utc"].dt.floor("D")
    totals = f.groupby("period").size()
    ages = range(0, 8)
    med, p10 = [], []
    for a in ages:
        arrived = f[f["lag_days"] <= a].groupby("period").size()
        frac = (arrived / totals).dropna()
        med.append(frac.median())
        p10.append(frac.quantile(0.10))

    fig, ax = plt.subplots(figsize=(6.2, 3.0))
    ax.plot(list(ages), med, "o-", color=BLUE, label="median day")
    ax.plot(list(ages), p10, "s--", color=RED, label="10th percentile day")
    ax.axhline(0.995, color=GREY, ls=":", lw=1)
    ax.text(0.1, 0.9965, "99.5% complete", fontsize=7.5, color=INK)
    ax.set_xlabel("days after the event")
    ax.set_ylabel("fraction of events arrived")
    ax.set_ylim(0.90, 1.005)
    ax.set_title("Set the exclusion window from the bad days, not the median")
    ax.legend(fontsize=8, loc="lower right")
    save(fig, "ch09-completeness-curve")


def fig_seasonality(t):
    r = t["readings"].query("sensor == 'temperature' and value > -999")
    daily = r.set_index("ts_utc")["value"].resample("D").median()
    roll = daily.rolling(28, center=True, min_periods=10).median()
    fig, ax = plt.subplots(figsize=(7.6, 3.0))
    ax.plot(daily.index, daily.to_numpy(), lw=0.5, color=GREY, label="daily median")
    ax.plot(roll.index, roll.to_numpy(), lw=1.8, color=BLUE, label="28-day median")
    ax.set_ylabel("temperature ($^\\circ$C)")
    ax.set_title("Separating 'is it rising' from 'is this the season when it rises'")
    ax.legend(fontsize=8)
    save(fig, "ch09-seasonality")


# --------------------------------------------------------------- chapter 16
def fig_case_study_effect(t):
    """The headline number shrinking as each correction is applied."""
    labels = ["Vendor claim\n(raw)", "After units\ncorrection",
              "Within older\nsites only"]
    values = [11.1, 4.5, 1.7]
    errs = [[0, 0, 4.6], [0, 0, 5.8 - 1.7]]

    fig, ax = plt.subplots(figsize=(6.2, 3.2))
    colors = [RED, BLUE, TEAL]
    ax.bar(range(3), values, color=colors, width=0.55)
    ax.errorbar([2], [1.7], yerr=[[4.6], [4.1]], fmt="none",
                ecolor=INK, capsize=4, lw=1.2)
    ax.axhline(4.0, color=INK, ls="--", lw=1)
    ax.text(2.45, 4.15, "4% payback threshold", fontsize=8, ha="right", color=INK)
    ax.axhline(0, color=GREY, lw=0.8)
    ax.set_xticks(range(3))
    ax.set_xticklabels(labels, fontsize=8.5)
    ax.set_ylabel("efficiency gain (%)")
    ax.set_title("The effect disappears as each correction is applied")
    save(fig, "ch16-case-study-effect")


FIGURES = [
    fig_sentinel_damage, fig_missingness_by_site,
    fig_breakdown_point, fig_bimodal_pen, fig_bin_width,
    fig_encoding_ranking, fig_missingness_matrix, fig_overplotting,
    fig_annotated_series,
    fig_completeness_curve, fig_seasonality,
    fig_case_study_effect,
]


def main() -> None:
    print("generating seaops (all defects enabled)...")
    tables = generate()
    print(f"  readings: {len(tables['readings']):,} rows")
    print("rendering figures:")
    for fn in FIGURES:
        fn(tables)
    print(f"\n{len(FIGURES)} figures written to {OUT}")



# ============================ additional figures ============================

def fig_units_drift(t):
    """Chapter 5: the log-ratio scan that exposes a unit change."""
    f = t["feed_events"]
    weekly = f.set_index("ts_utc")["qty"].resample("W").median()
    ratio = weekly / weekly.shift(1)
    log_ratio = np.log10(ratio)

    fig, axes = plt.subplots(2, 1, figsize=(7.4, 4.4), sharex=True,
                             gridspec_kw={"height_ratios": [2, 1]})
    axes[0].semilogy(weekly.index, weekly.to_numpy(), lw=1, color=BLUE)
    axes[0].set_ylabel("weekly median qty\n(log scale, as recorded)")
    axes[0].set_title("A units change is a step of a round factor")

    axes[1].axhline(0, color=GREY, lw=0.8)
    axes[1].plot(log_ratio.index, log_ratio.to_numpy(), lw=0.9, color=INK)
    hit = log_ratio[log_ratio.abs() > 1]
    axes[1].plot(hit.index, hit.to_numpy(), "o", color=RED, ms=5)
    for x, y in hit.items():
        axes[1].annotate(f"{y:.1f}", xy=(x, y), xytext=(6, -2),
                         textcoords="offset points", fontsize=8, color=RED)
    axes[1].set_ylabel("$\\log_{10}$ ratio")
    axes[1].set_xlabel("week")
    save(fig, "ch05-units-drift")


def fig_missingness_mechanisms(t):
    """Chapter 5: MCAR vs MAR shown as missing-rate by segment."""
    r = t["readings"].copy()
    r["missing"] = r["value"].le(-999)
    by_site = r.groupby("site_id", observed=True)["missing"].mean() * 100
    by_flag = r.groupby("quality_flag", observed=True)["missing"].mean() * 100

    fig, axes = plt.subplots(1, 2, figsize=(7.6, 2.9))
    axes[0].bar(range(len(by_site)), by_site.to_numpy(), color=RED, width=0.6)
    axes[0].set_xticks(range(len(by_site)))
    axes[0].set_xticklabels(by_site.index, rotation=35, ha="right", fontsize=7.5)
    axes[0].set_ylabel("% missing")
    axes[0].set_title("By site: large spread\n(rules out MCAR)", fontsize=9)

    axes[1].bar(range(len(by_flag)), by_flag.to_numpy(), color=TEAL, width=0.5)
    axes[1].set_xticks(range(len(by_flag)))
    axes[1].set_xticklabels(by_flag.index, fontsize=8)
    axes[1].set_title("By quality flag: flat\n(consistent with MCAR)", fontsize=9)
    fig.suptitle("Missingness structure is evidence about the mechanism",
                 y=1.03, fontsize=10, fontweight="bold")
    save(fig, "ch05-missingness-mechanisms")


def fig_simpson(t):
    """Chapter 8: pooled slope against within-group slopes."""
    rng = np.random.default_rng(SEED)
    fig, ax = plt.subplots(figsize=(6.6, 3.4))
    all_x, all_y = [], []
    for i, (cx, cy) in enumerate([(2, 9), (4, 7), (6, 5), (8, 3)]):
        x = rng.normal(cx, 0.55, 90)
        y = cy + 0.55 * (x - cx) + rng.normal(0, 0.3, 90)
        ax.scatter(x, y, s=9, alpha=0.55, color=[BLUE, TEAL, "#7a9e5c", "#b08a3e"][i],
                   linewidths=0, label=f"site {i+1}")
        m, b = np.polyfit(x, y, 1)
        xs = np.linspace(x.min(), x.max(), 10)
        ax.plot(xs, m * xs + b, color=[BLUE, TEAL, "#7a9e5c", "#b08a3e"][i], lw=1.6)
        all_x.append(x); all_y.append(y)
    X = np.concatenate(all_x); Y = np.concatenate(all_y)
    M, B = np.polyfit(X, Y, 1)
    xs = np.linspace(X.min(), X.max(), 10)
    ax.plot(xs, M * xs + B, color=RED, lw=2.4, ls="--", label="pooled")
    ax.set_xlabel("feed volume")
    ax.set_ylabel("growth rate")
    ax.set_title("Every site slopes up; pooled slopes down")
    ax.legend(fontsize=7.5, ncol=5, loc="upper center")
    save(fig, "ch08-simpson")


def fig_bootstrap(t):
    """Chapter 10: the bootstrap distribution of a median difference."""
    rng = np.random.default_rng(SEED)
    r = t["readings"].query("sensor == 'oxygen' and value > -999")
    a = r[r["site_id"] == "NO-TR"]["value"].sample(4000, random_state=SEED).to_numpy()
    b = r[r["site_id"] == "NO-FI"]["value"].sample(4000, random_state=SEED).to_numpy()
    diffs = []
    for _ in range(2000):
        ia = rng.integers(0, len(a), len(a))
        ib = rng.integers(0, len(b), len(b))
        diffs.append(np.median(b[ib]) - np.median(a[ia]))
    diffs = np.array(diffs)
    lo, hi = np.quantile(diffs, [0.025, 0.975])

    fig, ax = plt.subplots(figsize=(6.4, 3.0))
    ax.hist(diffs, bins=45, color=BLUE, edgecolor="white", linewidth=0.3)
    ax.axvline(lo, color=RED, ls="--", lw=1.2)
    ax.axvline(hi, color=RED, ls="--", lw=1.2)
    ax.axvline(0, color=INK, lw=1.2)
    ax.annotate(f"95% interval\n[{lo:.3f}, {hi:.3f}]",
                xy=(hi, ax.get_ylim()[1] * 0.72), xytext=(8, 0),
                textcoords="offset points", fontsize=8, color=RED)
    ax.set_xlabel("bootstrap median difference (mg/L)")
    ax.set_ylabel("resamples")
    ax.set_title("2000 resamples; the interval excludes zero")
    save(fig, "ch10-bootstrap")


def fig_outlier_masking(t):
    """Chapter 10: classical z-scores mask clustered outliers."""
    rng = np.random.default_rng(SEED)
    base = rng.normal(8.6, 0.5, 1000)
    counts_z, counts_mz = [], []
    # A moderate contaminant (6.5, about four sd out) rather than an extreme
    # one: masking is a phenomenon of MANY MODERATE outliers inflating the
    # denominator. A single wild value is caught by either method.
    ks = range(0, 141, 5)
    for k in ks:
        x = np.concatenate([base, np.full(k, 6.5)])
        z = np.abs((x - x.mean()) / x.std())
        med = np.median(x)
        mad = np.median(np.abs(x - med))
        mz = np.abs(0.6745 * (x - med) / mad)
        counts_z.append((z > 3).sum())
        counts_mz.append((mz > 3.5).sum())

    fig, ax = plt.subplots(figsize=(6.4, 3.0))
    ax.plot(list(ks), counts_z, "o-", color=RED, label="classical z > 3")
    ax.plot(list(ks), counts_mz, "s-", color=TEAL, label="modified z (MAD) > 3.5")
    ax.plot(list(ks), list(ks), ls=":", color=GREY, label="true number planted")
    ax.set_xlabel("number of outliers planted")
    ax.set_ylabel("number detected")
    ax.set_title("Masking: enough moderate outliers hide themselves\nfrom the classical rule")
    ax.legend(fontsize=8)
    save(fig, "ch10-outlier-masking")


def fig_drift(t):
    """Chapter 14: KS distance between a reference and later months."""
    from itertools import islice
    r = t["readings"].query("sensor == 'oxygen' and value > -999").copy()
    r["month"] = r["ts_utc"].dt.to_period("M")
    months = sorted(r["month"].unique())
    ref = r[r["month"] == months[0]]["value"].to_numpy()

    def ks(a, b):
        a = np.sort(a); b = np.sort(b)
        grid = np.union1d(a, b)
        fa = np.searchsorted(a, grid, "right") / len(a)
        fb = np.searchsorted(b, grid, "right") / len(b)
        return np.max(np.abs(fa - fb))

    xs, ys = [], []
    for m in months[1:]:
        cur = r[r["month"] == m]["value"].to_numpy()
        if len(cur) < 500:
            continue
        xs.append(str(m)); ys.append(ks(ref, cur))

    fig, ax = plt.subplots(figsize=(7.4, 3.0))
    colors = [RED if v >= 0.20 else ("#d9a441" if v >= 0.10 else TEAL) for v in ys]
    ax.bar(range(len(ys)), ys, color=colors, width=0.65)
    ax.axhline(0.10, color=GREY, ls="--", lw=1)
    ax.axhline(0.20, color=RED, ls="--", lw=1)
    ax.text(0.2, 0.105, "warn", fontsize=7.5, color=INK)
    ax.text(0.2, 0.205, "alert", fontsize=7.5, color=RED)
    ax.set_xticks(range(len(xs)))
    ax.set_xticklabels(xs, rotation=60, ha="right", fontsize=7)
    ax.set_ylabel("KS distance from reference month")
    ax.set_title("Drift measured as effect size, not significance")
    save(fig, "ch14-drift")


FIGURES += [fig_units_drift, fig_missingness_mechanisms, fig_simpson,
            fig_bootstrap, fig_outlier_masking, fig_drift]



# ============================ third batch ============================

def fig_grain_violation(t):
    """Chapter 1: what a duplicate key looks like when you plot it."""
    r = t["readings"].query("sensor == 'temperature'")
    dup = r.duplicated(subset=["pen_id", "sensor", "ts_utc"], keep=False)
    counts = pd.Series({
        "unique on\n(pen, sensor, ts)": (~dup).sum(),
        "violating\n(redelivery)": 0, "violating\n(two sensors)": 0,
    })
    v = r[dup]
    grp = v.groupby(["pen_id", "sensor", "ts_utc"], observed=True)["value"]
    varies = grp.nunique().gt(1)
    n_same = int((~varies).sum() * 2)
    n_diff = int(varies.sum() * 2)
    counts.iloc[1] = n_same
    counts.iloc[2] = n_diff

    fig, ax = plt.subplots(figsize=(6.6, 2.9))
    bars = ax.barh(range(3), counts.to_numpy(),
                   color=[TEAL, "#d9a441", RED], height=0.6)
    ax.set_yticks(range(3)); ax.set_yticklabels(counts.index, fontsize=8)
    ax.set_xscale("log")
    ax.set_xlabel("rows (log scale)")
    ax.set_title("Two kinds of grain violation, needing opposite responses")
    for i, v_ in enumerate(counts.to_numpy()):
        ax.text(v_ * 1.15, i, f"{int(v_):,}", va="center", fontsize=8)
    save(fig, "ch01-grain-violation")


def fig_scale_memory(t):
    """Chapter 13: memory by dtype choice."""
    r = t["readings"].copy()
    before = r.memory_usage(deep=True) / 1e6
    r2 = r.astype({"site_id": "category", "sensor": "category",
                   "sensor_serial": "category", "quality_flag": "category",
                   "value": "float32"})
    after = r2.memory_usage(deep=True) / 1e6
    cols = [c for c in before.index if c in after.index and before[c] > 1]

    x = np.arange(len(cols)); w = 0.38
    fig, ax = plt.subplots(figsize=(7.2, 3.0))
    ax.bar(x - w/2, [before[c] for c in cols], w, label="default dtypes", color=RED)
    ax.bar(x + w/2, [after[c] for c in cols], w, label="encoded to fit", color=TEAL)
    ax.set_xticks(x); ax.set_xticklabels(cols, rotation=30, ha="right", fontsize=8)
    ax.set_ylabel("MB")
    ax.set_title(f"Encoding columns as what they are: "
                 f"{before.sum():.0f} MB to {after.sum():.0f} MB")
    ax.legend(fontsize=8)
    save(fig, "ch13-memory")


def fig_cohort_survival(t):
    """Chapter 9: why a cohort table needs its counts."""
    rng = np.random.default_rng(SEED)
    ages = np.arange(0, 25)
    n0 = 200
    surviving = (n0 * np.exp(-0.06 * ages)).astype(int)
    # Weaker units leave earlier, so the survivors' mean rises with no
    # individual improving at all.
    observed = 5.0 + 1.6 * (1 - np.exp(-0.10 * ages))

    fig, ax1 = plt.subplots(figsize=(6.8, 3.1))
    ax1.plot(ages, observed, "o-", color=BLUE, ms=4)
    ax1.set_xlabel("months since commissioning")
    ax1.set_ylabel("mean growth of survivors", color=BLUE)
    ax1.tick_params(axis="y", labelcolor=BLUE)

    ax2 = ax1.twinx()
    ax2.bar(ages, surviving, color=GREY, alpha=0.35, width=0.7)
    ax2.set_ylabel("pens still reporting", color="dimgrey")
    ax2.grid(False)
    ax1.set_title("Improvement with age that is entirely attrition")
    save(fig, "ch09-cohort-survival")


FIGURES += [fig_grain_violation, fig_scale_memory, fig_cohort_survival]



# ============================ regression figures ============================

def fig_regression_variants(t):
    """Chapter 8: OLS, robust, and quantile fits answer different questions."""
    rng = np.random.default_rng(SEED)
    n = 400
    x = rng.uniform(0, 10, n)
    y = 2.0 + 0.8 * x + rng.normal(0, 0.6 + 0.18 * x, n)   # heteroscedastic
    # A small contaminated cluster, as operational data always has.
    x = np.append(x, rng.uniform(8.5, 9.5, 12))
    y = np.append(y, rng.normal(1.0, 0.3, 12))

    xs = np.linspace(0, 10, 50)
    ols = np.polyfit(x, y, 1)
    # Median regression by iteratively reweighted least squares (compact).
    w = np.ones_like(x)
    for _ in range(30):
        b = np.polyfit(x, y, 1, w=np.sqrt(w))
        r = y - np.polyval(b, x)
        w = 1.0 / np.maximum(np.abs(r), 1e-3)
    med = b

    fig, ax = plt.subplots(figsize=(6.8, 3.4))
    ax.scatter(x, y, s=10, alpha=0.45, color=BLUE, linewidths=0)
    ax.plot(xs, np.polyval(ols, xs), color=RED, lw=2, label="OLS (conditional mean)")
    ax.plot(xs, np.polyval(med, xs), color=TEAL, lw=2, ls="--",
            label="median regression (robust)")
    ax.annotate("contaminated cluster", xy=(9.0, 1.0), xytext=(4.6, 0.4),
                fontsize=8, color=INK,
                arrowprops=dict(arrowstyle="->", color=INK, lw=0.8))
    ax.set_xlabel("feed volume"); ax.set_ylabel("growth rate")
    ax.set_title("Twelve contaminated rows in 412 rotate the OLS line")
    ax.legend(fontsize=8, loc="upper left")
    save(fig, "ch08-regression-variants")


def fig_residuals(t):
    """Chapter 8: residual plots name which assumption failed."""
    rng = np.random.default_rng(SEED)
    n = 500
    x = rng.uniform(0, 10, n)

    cases = {
        "well behaved": 2 + 0.8 * x + rng.normal(0, 0.7, n),
        "curvature": 2 + 0.8 * x + 0.14 * (x - 5) ** 2 + rng.normal(0, 0.7, n),
        "heteroscedastic": 2 + 0.8 * x + rng.normal(0, 0.15 + 0.28 * x, n),
    }

    fig, axes = plt.subplots(1, 3, figsize=(9.4, 2.8), sharey=True)
    for ax, (name, y) in zip(axes, cases.items()):
        b = np.polyfit(x, y, 1)
        resid = y - np.polyval(b, x)
        ax.scatter(np.polyval(b, x), resid, s=7, alpha=0.4,
                   color=BLUE, linewidths=0)
        ax.axhline(0, color=RED, lw=1)
        ax.set_title(name, fontsize=9)
        ax.set_xlabel("fitted value", fontsize=8)
    axes[0].set_ylabel("residual")
    fig.suptitle("The same $R^2$ range, three different diagnoses",
                 y=1.04, fontsize=10, fontweight="bold")
    save(fig, "ch08-residuals")


def fig_quantile_slopes(t):
    """Chapter 8: slope varying across the conditional distribution."""
    rng = np.random.default_rng(SEED)
    n = 3000
    x = rng.uniform(0, 10, n)
    # Slope grows through the distribution: matters more on extreme days.
    y = 2 + 0.4 * x + rng.gumbel(0, 0.5 + 0.22 * x, n)

    taus = [0.1, 0.25, 0.5, 0.75, 0.9]
    slopes = []
    for tau in taus:
        b = np.array([0.0, 0.4])
        for _ in range(60):                     # simple gradient fit
            r = y - (b[0] + b[1] * x)
            g0 = np.mean(np.where(r > 0, tau, tau - 1))
            g1 = np.mean(x * np.where(r > 0, tau, tau - 1))
            b += 0.5 * np.array([g0, g1])
        slopes.append(b[1])

    fig, axes = plt.subplots(1, 2, figsize=(8.6, 3.2))
    axes[0].scatter(x, y, s=5, alpha=0.18, color=BLUE, linewidths=0)
    xs = np.linspace(0, 10, 20)
    for tau, sl, c in zip(taus, slopes, ["#9aa5ad", "#6f8fa6", BLUE, "#2a5d78", INK]):
        icept = np.quantile(y - sl * x, tau)
        axes[0].plot(xs, icept + sl * xs, color=c, lw=1.5, label=f"$\\tau$={tau}")
    axes[0].set_xlabel("feed volume"); axes[0].set_ylabel("growth rate")
    axes[0].set_title("Fits at five quantiles", fontsize=9)
    axes[0].legend(fontsize=7, ncol=2)

    axes[1].plot(taus, slopes, "o-", color=TEAL)
    axes[1].set_xlabel("$\\tau$"); axes[1].set_ylabel("slope")
    axes[1].set_title("Slope rises through the distribution", fontsize=9)
    save(fig, "ch08-quantile-slopes")


FIGURES += [fig_regression_variants, fig_residuals, fig_quantile_slopes]


# ------------------------------------------- chapter 12 (hypothesis testing)
def fig_permutation_null(t):
    """Chapter 12: permutation null vs the observed median difference."""
    rng = np.random.default_rng(SEED)
    r = t["readings"].query("sensor == 'oxygen' and value > -999")
    a = r[r["site_id"] == "NO-TR"]["value"].sample(2000, random_state=SEED).to_numpy()
    b = r[r["site_id"] == "NO-FI"]["value"].sample(2000, random_state=SEED).to_numpy()
    observed = np.median(b) - np.median(a)

    pooled = np.concatenate([a, b])
    n_a = len(a)
    null = np.empty(5000)
    for i in range(5000):
        rng.shuffle(pooled)
        null[i] = np.median(pooled[n_a:]) - np.median(pooled[:n_a])
    p = float((np.abs(null) >= abs(observed)).mean())

    fig, ax = plt.subplots(figsize=(6.4, 3.0))
    ax.hist(null, bins=45, color=GREY, edgecolor="white", linewidth=0.3,
            label="null: labels shuffled")
    ax.axvline(0, color=INK, lw=1.0)
    ax.axvline(observed, color=RED, lw=1.6)
    ax.annotate(f"observed\n{observed:.3f} mg/L\n(p = {p:.4f})",
                xy=(observed, ax.get_ylim()[1] * 0.62), xytext=(-8, 0),
                textcoords="offset points", fontsize=8, color=RED,
                ha="right")
    ax.set_xlabel("median difference under shuffled site labels (mg/L)")
    ax.set_ylabel("shuffles")
    ax.set_title("The noise floor, manufactured from the data itself")
    ax.legend(fontsize=8, loc="upper left")
    save(fig, "ch12h-permutation-null")


def fig_qq_normality(t):
    """Chapter 12: QQ signatures -- near-normal, heavy tails, bimodal."""
    rng = np.random.default_rng(SEED)
    n = 800
    samples = [
        ("near-normal pen", rng.normal(8.6, 0.5, n)),
        ("heavy-tailed pen", rng.standard_t(2.5, n) * 0.5 + 8.6),
        ("bimodal pen", np.concatenate([rng.normal(7.9, 0.3, n // 2),
                                        rng.normal(9.3, 0.3, n // 2)])),
    ]
    def norm_ppf(p):
        # Beasley-Springer-Moro rational approximation: keeps the
        # figures venv scipy-free. Accurate to ~1e-9, far beyond
        # what a printed QQ-plot can show.
        a = [-3.969683028665376e+01, 2.209460984245205e+02,
             -2.759285104469687e+02, 1.383577518672690e+02,
             -3.066479806614716e+01, 2.506628277459239e+00]
        b = [-5.447609879822406e+01, 1.615858368580409e+02,
             -1.556989798598866e+02, 6.680131188771972e+01,
             -1.328068155288572e+01]
        c = [-7.784894002430293e-03, -3.223964580411365e-01,
             -2.400758277161838e+00, -2.549732539343734e+00,
             4.374664141464968e+00, 2.938163982698783e+00]
        d = [7.784695709041462e-03, 3.224671290700398e-01,
             2.445134137142996e+00, 3.754408661907416e+00]
        p = np.asarray(p, dtype=float)
        out = np.empty_like(p)
        lo, hi = p < 0.02425, p > 1 - 0.02425
        mid = ~(lo | hi)
        q = np.sqrt(-2 * np.log(p[lo]))
        out[lo] = ((((((c[0]*q+c[1])*q+c[2])*q+c[3])*q+c[4])*q+c[5]) /
                   ((((d[0]*q+d[1])*q+d[2])*q+d[3])*q+1))
        q = np.sqrt(-2 * np.log(1 - p[hi]))
        out[hi] = -((((((c[0]*q+c[1])*q+c[2])*q+c[3])*q+c[4])*q+c[5]) /
                    ((((d[0]*q+d[1])*q+d[2])*q+d[3])*q+1))
        q = p[mid] - 0.5
        r = q * q
        out[mid] = ((((((a[0]*r+a[1])*r+a[2])*r+a[3])*r+a[4])*r+a[5])*q /
                    (((((b[0]*r+b[1])*r+b[2])*r+b[3])*r+b[4])*r+1))
        return out

    fig, axes = plt.subplots(1, 3, figsize=(6.4, 2.5), sharex=True)
    probs = (np.arange(1, n + 1) - 0.5) / n
    theo = norm_ppf(probs)
    for ax, (label, x) in zip(axes, samples):
        z = (np.sort(x) - x.mean()) / x.std()
        lim = [-3.4, 3.4]
        ax.plot(lim, lim, color=GREY, lw=1.0, ls=":")
        ax.plot(theo, z, ".", ms=2.2,
                color={"near-normal pen": TEAL,
                       "heavy-tailed pen": RED,
                       "bimodal pen": BLUE}[label])
        ax.set_xlim(lim); ax.set_ylim(lim)
        ax.set_title(label, fontsize=9)
        ax.set_xlabel("normal quantile")
    axes[0].set_ylabel("sample quantile (standardised)")
    save(fig, "ch12h-qq-normality")


FIGURES += [fig_permutation_null, fig_qq_normality]


if __name__ == "__main__":
    main()
