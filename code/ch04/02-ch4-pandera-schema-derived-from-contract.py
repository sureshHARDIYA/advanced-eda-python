# Extracted from chapters/4/chapter4.tex:139-173
# Label: lst:ch4-pandera-schema-derived-from-contract
# Caption: A Pandera schema derived from the contract

import pandas as pd
import pandera.pandas as pa
from pandera.typing import Series

SENTINELS = [-9999, -999]

class ReadingsSchema(pa.DataFrameModel):
    """Validation of readings against contracts/readings.yaml.

    The YAML is what a human reads; this is what fails the build.
    Keeping both is duplication, and it is worth it: prose that
    nothing enforces rots, and code that nothing explains gets
    deleted by whoever inherits it.
    """
    site_id: Series[str] = pa.Field(nullable=False)
    pen_id: Series[int] = pa.Field(ge=1, le=10_000)
    sensor: Series[str] = pa.Field(isin=["temperature", "oxygen", "salinity"])
    value: Series[float] = pa.Field(nullable=True)
    quality_flag: Series[str] = pa.Field(isin=["bad", "suspect", "good"])

    @pa.check("value", name="no_raw_sentinels")
    def sentinels_masked(cls, s: Series[float]) -> Series[bool]:
        """Sentinels must become NA at load, never reach an aggregate.

        This check exists because of the 2026-02 incident in which a
        capacity model averaged -9999 readings and recommended closing
        a site. See findings/2026-02-sentinel-incident.md.
        """
        return ~s.isin(SENTINELS)

    class Config:
        unique = ["pen_id", "sensor", "sensor_serial", "ts_utc"]
        strict = False   # tolerate new columns; fail on missing ones
