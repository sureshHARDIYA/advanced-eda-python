"""Tests for the support modules the book imports from.

These exist because the book teaches from these functions. If a signature
here drifts from what a listing calls, a reader hits the error before the
author does, so every public entry point the chapters import is exercised.
"""

from __future__ import annotations

import numpy as np
import pandas as pd
import pytest

from seaops.clean import (dedupe_redelivery, mask_sentinels,
                          normalise_feed_units, to_utc)
from seaops.contracts import gate, load_contract, validate
from seaops.generate import DEFECTS, generate
from seaops.panel import joined, readings_wide
from seaops.profile import grain_check, profile
from seaops.relationships import (interaction_scan, simpson_check,
                                  stratified_association)
from seaops.stats import block_bootstrap_ci, effect_size


@pytest.fixture(scope="module")
def tables():
    return generate()


# --- generator ------------------------------------------------------------

def test_generate_returns_all_five_tables(tables):
    assert set(tables) == {"sites", "pens", "readings", "feed_events", "growth"}


def test_feed_events_carry_local_time_and_zone(tables):
    # Chapter 19's pipeline calls to_utc(feed, "ts_local", "tz").
    feed = tables["feed_events"]
    assert {"ts_local", "tz"} <= set(feed.columns)
    assert feed["ts_local"].dt.tz is None, "ts_local must be naive wall clock"


def test_growth_supports_fcr(tables):
    growth = tables["growth"]
    assert {"pen_id", "ts_utc", "growth_kg", "biomass_kg"} <= set(growth.columns)
    assert (growth["growth_kg"] > 0).all()


def test_defects_are_switchable(tables):
    off = generate(defects={d: False for d in DEFECTS})
    assert not off["readings"]["value"].eq(-9999).any()
    assert off["feed_events"]["unit"].eq("kg").all()


def test_generator_is_deterministic():
    a = generate()["readings"]
    b = generate()["readings"]
    pd.testing.assert_frame_equal(a, b)


# --- clean ----------------------------------------------------------------

def test_mask_sentinels_preserves_the_raw_value(tables):
    out = mask_sentinels(tables["readings"])
    assert out["value"].eq(-9999).any(), "raw column must keep the evidence"
    assert not out["value_clean"].eq(-9999).any()
    assert out["defect_sentinel"].sum() == out["value"].eq(-9999).sum()


def test_normalise_feed_units_reads_the_column_not_the_date(tables):
    feed = normalise_feed_units(tables["feed_events"])
    # qty_kg is the ground truth the generator recorded before encoding units.
    np.testing.assert_allclose(feed["feed_kg"], feed["qty_kg"], rtol=1e-9)


def test_normalise_feed_units_rejects_unknown_units(tables):
    bad = tables["feed_events"].head(10).assign(unit="stone")
    with pytest.raises(ValueError, match="unmapped feed units"):
        normalise_feed_units(bad)


def test_dedupe_redelivery_drops_only_identical_payloads(tables):
    readings = tables["readings"]
    grain = ["pen_id", "sensor", "sensor_serial", "ts_utc"]
    out = dedupe_redelivery(readings, key=grain, payload=["value"],
                            order_by="ingested_at")
    assert len(out) < len(readings)
    assert not out.duplicated(grain + ["value"]).any()


def test_to_utc_round_trips(tables):
    feed = tables["feed_events"].head(2000)
    out = to_utc(feed)
    assert "ts_ambiguous" in out.columns
    assert str(out["ts_utc"].dt.tz) == "UTC"


# --- contracts ------------------------------------------------------------

def test_gate_accepts_conforming_data():
    # Redelivery deliberately breaks the grain, so the gate must be checked
    # against a table where that defect (and only that one) is switched off.
    clean = generate(defects={"redelivery": False})
    readings = clean["readings"]
    assert len(gate(readings, name="readings")) == len(readings)


def test_gate_refuses_a_broken_grain(tables):
    doubled = pd.concat([tables["readings"].head(100)] * 2, ignore_index=True)
    with pytest.raises(ValueError, match="contract violation"):
        gate(doubled, name="readings")


def test_gate_flags_the_redelivery_defect(tables):
    # With redelivery on (the default), the raw table is not conforming --
    # that is the point of Chapter 4's gate: it must catch this, not wave it
    # through.
    with pytest.raises(ValueError, match="contract violation"):
        gate(tables["readings"], name="readings")


def test_contract_allows_the_sentinel_through():
    # The sentinel must be observable at the contract layer, not rejected,
    # or Chapter 5 has nothing to count. Check against sentinel-only data so
    # the (separate) redelivery defect doesn't also trip the grain check.
    contract = load_contract("readings")
    assert "ge" not in contract["columns"]["value"]
    only_sentinels = generate(defects={
        d: False for d in DEFECTS if d != "sentinels"
    })
    assert validate(only_sentinels["readings"], contract, "readings") == []


# --- profile --------------------------------------------------------------

def test_profile_flags_missingness_and_constants(tables):
    out = profile(tables["readings"], sample=50_000)
    assert {"column", "null_pct", "n_unique", "top_value_pct"} <= set(out.columns)
    assert len(out) == tables["readings"].shape[1]


def test_grain_check_finds_the_planted_duplicates(tables):
    dupes = grain_check(tables["readings"],
                        ["pen_id", "sensor", "sensor_serial", "ts_utc"])
    assert len(dupes) > 0, "redelivery defect should violate the grain"


# --- panel ----------------------------------------------------------------

def test_readings_wide_has_the_columns_chapter_8_uses(tables):
    wide = readings_wide(tables)
    for col in ["temp_c", "oxygen", "salinity", "feed_kg",
                "growth_rate", "site_id", "ts_utc"]:
        assert col in wide.columns, f"Chapter 8 references {col}"


def test_readings_wide_keeps_one_serial_per_pen(tables):
    wide = readings_wide(tables)
    assert not wide.duplicated(["pen_id", "ts_utc"]).any()


def test_joined_has_the_columns_chapter_19_uses(tables):
    j = joined(tables)
    for col in ["feed_kg", "growth_kg", "fcr", "automated_feeding",
                "automated_feeding_int", "site_age_years", "site_id"]:
        assert col in j.columns, f"Chapter 19 references {col}"


def test_the_case_study_effect_shrinks_under_conditioning(tables):
    """The whole argument of Chapter 19, as an assertion.

    The naive pilot comparison overstates automation's benefit because the
    pilot ran at the newest sites. Conditioning on site age should shrink the
    gain substantially, towards the ~2% the generator actually plants.
    """
    j = joined(tables)

    def gain(df):
        f = df.groupby("automated_feeding", observed=True).apply(
            lambda g: g["feed_kg"].sum() / g["growth_kg"].sum(),
            include_groups=False)
        return 100 * (f[False] - f[True]) / f[False]

    unconditioned = gain(j)
    bands = pd.qcut(j["site_age_years"], 3, duplicates="drop")
    within = [gain(g) for _, g in j.groupby(bands, observed=True)
              if g["automated_feeding"].nunique() == 2]

    assert unconditioned > 4, "the confounded comparison should look strong"
    assert all(w < unconditioned for w in within), "conditioning must shrink it"
    assert max(within) < 3, "the true planted effect is about 2%"


def test_both_arms_exist_in_every_age_stratum(tables):
    """Without overlap the case study could not be adjusted, only abandoned."""
    j = joined(tables)
    bands = pd.qcut(j["site_age_years"], 3, duplicates="drop")
    for _, g in j.groupby(bands, observed=True):
        assert g["automated_feeding"].nunique() == 2


# --- relationships and stats ---------------------------------------------

def test_simpson_check_returns_the_documented_columns(tables):
    out = simpson_check(joined(tables), x="automated_feeding_int", y="fcr",
                        by="site_id")
    assert {"site_id", "n", "slope", "pooled_slope",
            "sign_disagrees"} <= set(out.columns)


def test_stratified_association_returns_the_documented_columns(tables):
    out = stratified_association(joined(tables), x="automated_feeding_int",
                                 y="fcr", by="site_age_years", bins=3)
    assert {"stratum", "n", "spearman", "overall",
            "shrinkage"} <= set(out.columns)


def test_interaction_scan_reports_slope_variation(tables):
    out = interaction_scan(readings_wide(tables), x="feed_kg",
                           y="growth_rate", z="temp_c")
    assert "slope_range" in out.columns


def test_effect_size_reports_three_views(tables):
    j = joined(tables)
    auto = j[j["automated_feeding"]]["fcr"]
    manual = j[~j["automated_feeding"]]["fcr"]
    out = effect_size(manual, auto)
    assert {"absolute_diff", "relative_diff_pct", "robust_d"} <= set(out.index)
    assert out["absolute_diff"] < 0, "automated feeding should lower FCR"


def test_block_bootstrap_is_wider_than_a_naive_one(tables):
    """The point of the block bootstrap: honest intervals are wider."""
    rng = np.random.default_rng(0)
    walk = pd.Series(np.cumsum(rng.normal(0, 1, 2000)))
    blocked = block_bootstrap_ci(walk, block=100, n_boot=300)
    naive = block_bootstrap_ci(walk, block=1, n_boot=300)
    assert (blocked["hi"] - blocked["lo"]) > (naive["hi"] - naive["lo"])
