"""Data-contract tests — the passive-inspection scripts turned into a suite.

Run with:  pip install -e ".[ai]" && pytest
"""

from __future__ import annotations

import pandas as pd

from seaops import DEFECTS, generate
from seaops.verify import verify, verify_all

TABLES = {"sites", "pens", "readings", "feed_events", "growth"}


def test_generate_returns_all_tables():
    assert set(generate()) == TABLES


def test_deterministic_given_seed():
    a, b = generate(), generate()
    for name in TABLES:
        pd.testing.assert_frame_equal(a[name], b[name])


def test_sentinel_defect_moves_the_mean():
    def temp_mean(t):
        r = t["readings"]
        return r.loc[r["sensor"] == "temperature", "value"].mean()

    on = temp_mean(generate())
    off = temp_mean(generate(defects={"sentinels": False}))
    assert on < 0 < off, "sentinels should drag the mean below freezing"


def test_clean_baseline_has_no_anomalies():
    clean = generate(defects={d: False for d in DEFECTS})
    reports = verify_all(clean)
    offenders = {n: r.anomalies for n, r in reports.items() if not r.passed}
    assert not offenders, offenders


def test_defects_on_are_caught_by_the_gate():
    r = verify(generate()["readings"], "readings")
    kinds = {a.anomaly_type for a in r.anomalies}
    assert "sentinel_value" in kinds
    assert "grain_collision" in kinds  # redelivery duplicates the grain


def test_unit_drift_detected_on_feed_events():
    r = verify(generate()["feed_events"], "feed_events")
    assert any(a.anomaly_type == "unit_drift" for a in r.anomalies)
