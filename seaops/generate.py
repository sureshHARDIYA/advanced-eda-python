"""Generate the `seaops` dataset used throughout the book.

Every defect is switchable. Re-running an analysis with one defect disabled is
the fastest way to learn what that defect costs you, which is why this exists
as a generator rather than a downloadable snapshot.

    from seaops.generate import generate, DEFECTS
    tables = generate()                                  # all defects on
    clean  = generate(defects={d: False for d in DEFECTS})  # all off

Deterministic given a seed: the same seed produces byte-identical output, so
figures in the book can be regenerated exactly.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

SEED = 20260301

# Each flag maps to a defect described in Chapter 1.
DEFECTS = {
    "sentinels": True,        # failed sensors report -9999 rather than null
    "redelivery": True,       # at-least-once delivery duplicates ~0.3% of rows
    "units_drift": True,      # feed recorded in grams until 2025-02-14
    "late_arrival": True,     # tablets sync late; recent days incomplete
    "outage": True,           # one site loses 11 consecutive days
    "reused_pen_ids": True,   # pen_id reused after a refit
    "dst_ambiguity": True,    # local wall-clock times with no offset
}

SITES = [
    # site_id, region, tz, commissioned, is_new
    ("NO-TR", "Trondelag", "Europe/Oslo", "2016-04-01", False),
    ("NO-VE", "Vestland", "Europe/Oslo", "2014-08-01", False),
    ("NO-NO", "Nordland", "Europe/Oslo", "2015-06-01", False),
    ("NO-FI", "Finnmark", "Europe/Oslo", "2023-03-01", True),
    ("NO-MR", "More", "Europe/Oslo", "2022-11-01", True),
    ("NO-RO", "Rogaland", "Europe/Oslo", "2013-02-01", False),
]

SENSORS = {
    # sensor: (baseline, seasonal amplitude, noise sd, valid range)
    "temperature": (9.0, 4.5, 0.6, (-2, 30)),
    "oxygen": (8.6, -1.2, 0.5, (0, 20)),
    "salinity": (33.5, 0.8, 0.4, (0, 40)),
}

START = pd.Timestamp("2024-06-01", tz="UTC")
END = pd.Timestamp("2026-03-15", tz="UTC")


def _seasonal(ts: pd.DatetimeIndex, amplitude: float) -> np.ndarray:
    """Annual cycle, peaking in late summer."""
    day_of_year = ts.dayofyear.to_numpy()
    return amplitude * np.sin(2 * np.pi * (day_of_year - 110) / 365.25)


def generate(seed: int = SEED, defects: dict | None = None,
             n_pens_per_site: int = 8, freq: str = "6h") -> dict:
    """Build the seaops tables. Returns a dict of DataFrames."""
    flags = {**DEFECTS, **(defects or {})}
    rng = np.random.default_rng(seed)

    sites = pd.DataFrame(
        SITES, columns=["site_id", "region", "tz", "commissioned_at", "is_new"]
    )
    sites["commissioned_at"] = pd.to_datetime(sites["commissioned_at"])

    # ---- pens -------------------------------------------------------------
    pens = []
    for site_id, *_rest in SITES:
        for k in range(n_pens_per_site):
            pens.append({
                "pen_id": f"{site_id}-P{k + 1:02d}",
                "site_id": site_id,
                "commissioned_at": pd.Timestamp("2024-01-01"),
                "decommissioned_at": pd.NaT,
                # Refitted pens carry two sensors of the same type (Chapter 1).
                "refitted": bool(flags["reused_pen_ids"] and k < 2),
            })
    pens = pd.DataFrame(pens)

    # ---- readings ---------------------------------------------------------
    stamps = pd.date_range(START, END, freq=freq, tz="UTC")
    rows = []
    for _, pen in pens.iterrows():
        site_new = bool(sites.loc[sites.site_id == pen.site_id, "is_new"].iloc[0])
        serials = ["A", "B"] if pen.refitted else ["A"]
        for sensor, (base, amp, sd, _rng_valid) in SENSORS.items():
            for serial in serials:
                # The second sensor sits deeper: this is the bimodality that
                # Chapter 6's ECDF screen finds and Chapter 1's grain check
                # explains.
                offset = -3.8 if serial == "B" else 0.0
                signal = (base + offset
                          + _seasonal(stamps, amp)
                          + rng.normal(0, sd, len(stamps)))
                if site_new and sensor == "oxygen":
                    signal += 0.35        # newer sites have better aeration
                rows.append(pd.DataFrame({
                    "site_id": pen.site_id,
                    "pen_id": pen.pen_id,
                    "sensor_serial": serial,
                    "sensor": sensor,
                    "ts_utc": stamps,
                    "value": signal,
                }))
    readings = pd.concat(rows, ignore_index=True)

    # Round to whole seconds: sub-microsecond offsets clash with pandas
    # datetime64[us] resolution and buy nothing.
    readings["ingested_at"] = readings["ts_utc"] + pd.to_timedelta(
        np.round(rng.gamma(2.0, 90, len(readings))), unit="s"
    )
    readings["quality_flag"] = rng.choice(
        ["good", "suspect", "bad"], len(readings), p=[0.95, 0.04, 0.01]
    )

    if flags["sentinels"]:
        # Failed sensors report -9999. Concentrated at one site, so that
        # Chapter 1's missingness-by-segment query has something to find.
        hit = rng.random(len(readings)) < 0.0015
        hit |= (readings["site_id"].eq("NO-NO")
                & (rng.random(len(readings)) < 0.012))
        readings.loc[hit, "value"] = -9999.0

    if flags["outage"]:
        gap0 = pd.Timestamp("2025-09-04", tz="UTC")
        gap1 = gap0 + pd.Timedelta(days=11)
        drop = (readings["site_id"].eq("NO-VE")
                & readings["ts_utc"].between(gap0, gap1))
        readings = readings[~drop]

    if flags["redelivery"]:
        dup = readings.sample(frac=0.003, random_state=seed)
        dup = dup.assign(ingested_at=dup["ingested_at"] + pd.Timedelta("45s"))
        readings = pd.concat([readings, dup], ignore_index=True)

    # ---- feed events ------------------------------------------------------
    days = pd.date_range(START, END, freq="D", tz="UTC")
    feed_rows = []
    for _, pen in pens.iterrows():
        site_new = bool(sites.loc[sites.site_id == pen.site_id, "is_new"].iloc[0])
        automated = site_new          # pilot ran at the newest sites (Ch16)
        base_kg = 42.0 + rng.normal(0, 3)
        season = 1 + 0.25 * np.sin(2 * np.pi * (days.dayofyear - 110) / 365.25)
        qty = base_kg * season * rng.lognormal(0, 0.12, len(days))
        feed_rows.append(pd.DataFrame({
            "pen_id": pen.pen_id, "site_id": pen.site_id,
            "ts_utc": days, "qty_kg": qty,
            "automated_feeding": automated,
        }))
    feed = pd.concat(feed_rows, ignore_index=True)

    feed["ingested_at"] = feed["ts_utc"] + pd.Timedelta("2h")
    if flags["late_arrival"]:
        late = rng.random(len(feed)) < 0.04
        feed.loc[late, "ingested_at"] += pd.to_timedelta(
            np.round(rng.uniform(24, 96, late.sum())), unit="h"
        )

    feed["qty"] = feed["qty_kg"]
    feed["unit"] = "kg"
    if flags["units_drift"]:
        cutover = pd.Timestamp("2025-02-14", tz="UTC")
        pre = feed["ts_utc"] < cutover
        feed.loc[pre, "qty"] = feed.loc[pre, "qty_kg"] * 1000.0
        feed.loc[pre, "unit"] = "g"

    return {"sites": sites, "pens": pens, "readings": readings,
            "feed_events": feed}


if __name__ == "__main__":
    tables = generate()
    for name, df in tables.items():
        print(f"{name:>12}: {len(df):>9,} rows, {df.shape[1]} cols")
