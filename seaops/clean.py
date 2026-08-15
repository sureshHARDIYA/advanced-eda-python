"""Evidence-preserving cleaning steps for the `seaops` tables.

Every function here follows the rule from Chapter 5: cleaning is a reversible
classification exercise, not a repair. Nothing is dropped without a named
defect class, and the raw value is preserved alongside the derived one
wherever a reader might reasonably want to audit the treatment.

    from seaops.clean import (to_utc, normalise_feed_units,
                              mask_sentinels, dedupe_redelivery)
"""

from __future__ import annotations

import numpy as np
import pandas as pd

SENTINEL = -9999.0


def to_utc(df: pd.DataFrame, local_col: str = "ts_local",
           tz_col: str = "tz", out: str = "ts_utc") -> pd.DataFrame:
    """Resolve naive local wall-clock stamps to UTC, per row's own zone.

    Tablets record local time with no offset, so the hour repeated at the
    autumn DST transition is genuinely ambiguous. We resolve ambiguity to the
    first (summer-time) occurrence and shift non-existent spring-forward times
    forward, then record which rows were affected rather than silently
    picking. `ts_ambiguous` is the column a reviewer will ask about.
    """
    out_frames = []
    for tz, group in df.groupby(tz_col, observed=True):
        naive = pd.to_datetime(group[local_col]).dt.tz_localize(None)
        localised = naive.dt.tz_localize(
            tz, ambiguous=True, nonexistent="shift_forward"
        )
        # A stamp is ambiguous when both DST readings are legal.
        try:
            naive.dt.tz_localize(tz, ambiguous="raise",
                                 nonexistent="shift_forward")
            ambiguous = pd.Series(False, index=group.index)
        except Exception:
            first = naive.dt.tz_localize(tz, ambiguous=True,
                                         nonexistent="shift_forward")
            second = naive.dt.tz_localize(tz, ambiguous=False,
                                          nonexistent="shift_forward")
            ambiguous = first != second
        out_frames.append(group.assign(**{
            out: localised.dt.tz_convert("UTC"),
            "ts_ambiguous": ambiguous,
        }))
    return pd.concat(out_frames).loc[df.index]


def normalise_feed_units(feed: pd.DataFrame, qty: str = "qty",
                         unit: str = "unit", out: str = "feed_kg"
                         ) -> pd.DataFrame:
    """Convert feed quantities to kilograms using the `unit` column.

    The important word is *column*. The cutover date is documented as
    2025-02-14, but the pilot sites switched five months early, so any
    conversion keyed on the date rather than the recorded unit mis-scales
    precisely the rows the case study compares. Read the column.
    """
    factor = feed[unit].map({"kg": 1.0, "g": 0.001})
    if factor.isna().any():
        unknown = sorted(feed.loc[factor.isna(), unit].unique())
        raise ValueError(f"unmapped feed units: {unknown}")
    return feed.assign(**{out: feed[qty] * factor})


def mask_sentinels(readings: pd.DataFrame, value: str = "value",
                   sentinel: float = SENTINEL, out: str = "value_clean"
                   ) -> pd.DataFrame:
    """Mask the -9999 failure code to NaN, preserving the raw column.

    A sentinel is not a measurement, so it must not reach a mean. It is also
    evidence of sensor failure, so it must not be deleted. Masking to a new
    column satisfies both: `defect_sentinel` keeps the count available for the
    missingness analysis in Chapter 7.
    """
    is_sentinel = readings[value].eq(sentinel)
    return readings.assign(**{
        out: readings[value].mask(is_sentinel, np.nan),
        "defect_sentinel": is_sentinel,
    })


def dedupe_redelivery(df: pd.DataFrame, key: list[str], payload: list[str],
                      order_by: str) -> pd.DataFrame:
    """Drop at-least-once redeliveries, keeping the first arrival.

    A redelivery is a row with the same key *and* the same payload, arriving
    again later. That is different from a genuine correction, which shares the
    key but changes the payload -- those are kept, because discarding them
    would destroy the amendment history. Sorting by `order_by` makes "first"
    mean first observed rather than first in file order.
    """
    ordered = df.sort_values(order_by, kind="stable")
    duplicated = ordered.duplicated(subset=key + payload, keep="first")
    return ordered.loc[~duplicated].sort_index()
