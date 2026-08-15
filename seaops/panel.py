"""Analysis-ready panels built from the raw `seaops` tables.

The raw tables are deliberately awkward: `readings` is long-format telemetry
at six-hour resolution with a serial column most people miss, while `feed` and
`growth` are daily. Most chapters want one of two shapes, and reprinting the
reshaping code in every chapter would bury the point being made, so it lives
here.

    from seaops.panel import readings_wide, joined

`readings_wide` is one row per pen per instant, sensors as columns -- the
shape Chapter 8's association work needs. `joined` is one row per pen per day
with feed, growth, and the site attributes -- the shape Chapter 19's case
study needs.

Both take the dict returned by `seaops.generate.generate()`.
"""

from __future__ import annotations

import pandas as pd

from .clean import mask_sentinels, normalise_feed_units


def _feed_kg_daily(tables: dict) -> pd.DataFrame:
    """Daily feed in kilograms, unit column honoured (never the date)."""
    feed = normalise_feed_units(tables["feed_events"])
    return (feed.groupby(["pen_id", "site_id", "ts_utc"], observed=True)
                ["feed_kg"].sum().reset_index())


def readings_wide(tables: dict, serial: str = "A") -> pd.DataFrame:
    """One row per pen per instant, with each sensor as its own column.

    Two decisions worth stating. Sentinels are masked first, so a -9999 never
    reaches a correlation. And only one sensor serial is kept: refitted pens
    carry two sensors of the same type sitting at different depths, so
    pivoting without filtering would silently average a 3.8-degree offset into
    every temperature reading. That is the Chapter 1 grain trap, and it is
    exactly the kind of thing that makes a correlation matrix lie.

    Returns columns: pen_id, site_id, ts_utc, temp_c, oxygen, salinity,
    feed_kg, growth_rate.
    """
    readings = mask_sentinels(tables["readings"])
    readings = readings[readings["sensor_serial"].eq(serial)]

    wide = (readings.pivot_table(index=["pen_id", "site_id", "ts_utc"],
                                 columns="sensor", values="value_clean",
                                 observed=True)
                    .reset_index()
                    .rename_axis(columns=None)
                    .rename(columns={"temperature": "temp_c"}))

    # Feed and growth are daily; readings are six-hourly. Join on the day.
    wide["_day"] = wide["ts_utc"].dt.floor("D")

    feed = _feed_kg_daily(tables).rename(columns={"ts_utc": "_day"})
    growth = tables["growth"].assign(
        growth_rate=lambda d: d["growth_kg"] / d["biomass_kg"]
    ).rename(columns={"ts_utc": "_day"})[["pen_id", "_day", "growth_rate"]]

    out = (wide.merge(feed[["pen_id", "_day", "feed_kg"]],
                      on=["pen_id", "_day"], how="left")
               .merge(growth, on=["pen_id", "_day"], how="left")
               .drop(columns="_day"))
    return out


def joined(tables: dict) -> pd.DataFrame:
    """One row per pen per day: feed, growth, FCR, and site attributes.

    Feed conversion ratio is feed_kg / growth_kg, and lower is better. The two
    columns the case study turns on are `automated_feeding` -- which is the
    treatment -- and `site_age_years`, which is the confounder, because the
    pilot ran at the newest sites.

    Returns columns: pen_id, site_id, ts_utc, feed_kg, growth_kg, fcr,
    automated_feeding, automated_feeding_int, site_age_years.
    """
    feed = _feed_kg_daily(tables)
    automated = (tables["feed_events"]
                 .groupby("pen_id", observed=True)["automated_feeding"]
                 .first().rename("automated_feeding"))
    growth = tables["growth"][["pen_id", "ts_utc", "growth_kg"]]

    sites = tables["sites"][["site_id", "commissioned_at"]].copy()
    start = feed["ts_utc"].min()
    sites["site_age_years"] = (
        (start - sites["commissioned_at"].dt.tz_localize("UTC")).dt.days / 365.25
    )

    out = (feed.merge(growth, on=["pen_id", "ts_utc"], how="inner")
               .merge(automated, on="pen_id", how="left")
               .merge(sites[["site_id", "site_age_years"]],
                      on="site_id", how="left"))

    out["fcr"] = out["feed_kg"] / out["growth_kg"]
    out["automated_feeding_int"] = out["automated_feeding"].astype(int)
    return out
