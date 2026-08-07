"""A schema-aware verification gate — the programmatic form of the book's AI step.

The book argues that an LLM in an EDA loop should return *structured, validated*
findings, not prose. This module defines that structure with Pydantic and ships a
deterministic checker that populates it directly from the data — no model call,
no API key, fully reproducible.

Use it two ways:

1. As-is, as a fast rule-based gate in CI or a pipeline:

       from seaops import generate
       from seaops.verify import verify
       report = verify(generate()["readings"], table_name="readings")
       assert not report.anomalies, report.model_dump_json(indent=2)

2. As the response_model / output schema for an LLM call, so the model is forced
   to answer in the same validated shape the rule-based checker produces. The
   deterministic checker then becomes the ground-truth test for the AI one.

Requires the `ai` extra:  pip install -e ".[ai]"
"""

from __future__ import annotations

from typing import Literal

import pandas as pd
from pydantic import BaseModel, Field

AnomalyType = Literal[
    "sentinel_value",
    "unit_drift",
    "grain_collision",
    "missing_segment",
    "out_of_range",
]


class ColumnAnomaly(BaseModel):
    """One defect found in one column, with enough context to act on it."""

    column_name: str
    anomaly_type: AnomalyType = Field(
        description="e.g., sentinel_value, unit_drift, grain_collision"
    )
    affected_rows_pct: float = Field(ge=0.0, le=100.0)
    recommended_action: str


class EDAVerificationReport(BaseModel):
    """The whole-table verdict an EDA gate emits (LLM or rule-based)."""

    table_name: str
    row_count: int
    inferred_grain: list[str]
    anomalies: list[ColumnAnomaly] = Field(default_factory=list)

    @property
    def passed(self) -> bool:
        return not self.anomalies


# Declared grain per seaops table — the key set a clean row should be unique on.
GRAINS: dict[str, list[str]] = {
    "readings": ["pen_id", "sensor", "sensor_serial", "ts_utc"],
    "feed_events": ["pen_id", "ts_utc"],
    "sites": ["site_id"],
    "pens": ["pen_id"],
}


def verify(df: pd.DataFrame, table_name: str) -> EDAVerificationReport:
    """Deterministic, rule-based verification of one seaops table."""
    grain = [c for c in GRAINS.get(table_name, []) if c in df.columns]
    n = len(df)
    anomalies: list[ColumnAnomaly] = []

    def pct(mask) -> float:
        return float(mask.mean() * 100.0) if n else 0.0

    # Sentinel values masquerading as data.
    if "value" in df.columns:
        sent = df["value"] == -9999.0
        if sent.any():
            anomalies.append(ColumnAnomaly(
                column_name="value",
                anomaly_type="sentinel_value",
                affected_rows_pct=round(pct(sent), 4),
                recommended_action="Replace -9999 with NA before any aggregation.",
            ))

    # Unit drift: a single quantity column recorded in more than one unit.
    if "unit" in df.columns and df["unit"].nunique(dropna=True) > 1:
        units = sorted(df["unit"].dropna().unique().tolist())
        anomalies.append(ColumnAnomaly(
            column_name="unit",
            anomaly_type="unit_drift",
            affected_rows_pct=round(pct(df["unit"].ne(df["unit"].mode().iloc[0])), 4),
            recommended_action=f"Normalise to one unit before summing; found {units}.",
        ))

    # Grain collisions: duplicate rows on the declared key.
    if grain:
        dup = df.duplicated(subset=grain, keep=False)
        if dup.any():
            anomalies.append(ColumnAnomaly(
                column_name="+".join(grain),
                anomaly_type="grain_collision",
                affected_rows_pct=round(pct(dup), 4),
                recommended_action="Deduplicate on the grain key; check at-least-once delivery.",
            ))

    return EDAVerificationReport(
        table_name=table_name,
        row_count=n,
        inferred_grain=grain,
        anomalies=anomalies,
    )


def verify_all(tables: dict[str, pd.DataFrame]) -> dict[str, EDAVerificationReport]:
    return {name: verify(df, name) for name, df in tables.items()}


if __name__ == "__main__":
    from seaops.generate import generate

    for name, report in verify_all(generate()).items():
        flag = "PASS" if report.passed else f"{len(report.anomalies)} anomaly(ies)"
        print(f"{name:>12}: {flag}")
        for a in report.anomalies:
            print(f"             - {a.anomaly_type} on {a.column_name} "
                  f"({a.affected_rows_pct}%): {a.recommended_action}")
