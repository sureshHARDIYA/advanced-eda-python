# Extracted from chapters/3/chapter3.tex:433-454
# Label: lst:ch3-encoding-discovered-defect-as-permanent
# Caption: Encoding a discovered defect as a permanent check

import pandas as pd
import pytest

def test_sentinels_are_masked_before_aggregation(readings):
    """Regression: 2026-02 capacity model recommended closing a site.

    Cause: -9999 sentinels in readings.value were included in a mean.
    This test exists so that never happens quietly again.
    """
    assert not readings["value"].isin([-9999, -999]).any(), (
        "raw sentinels reached an analysis frame; mask them at load"
    )

def test_grain_matches_contract(readings, contract):
    key = contract["grain"]
    dupes = readings.duplicated(subset=key, keep=False).sum()
    assert dupes == 0, (
        f"{dupes:,} rows violate the contracted grain {key}. "
        "Either the contract is stale or the loader lost a key column."
    )
