# Extracted from chapters/18/chapter18.tex:101-130
# Label: lst:ch18-contracts
# Caption: Validating the core \texttt{seaops} contracts

import pandas as pd
import pandera as pa
from pandera.typing import Series

class ReadingContract(pa.DataFrameModel):
    site_id: Series[str] = pa.Field(nullable=False)
    pen_id: Series[str] = pa.Field(nullable=False)
    sensor: Series[str] = pa.Field(isin=["oxygen", "temperature"])
    sensor_serial: Series[str] = pa.Field(nullable=False)
    ts_utc: Series[pd.Timestamp] = pa.Field(nullable=False)
    value: Series[float] = pa.Field(nullable=True)

    class Config:
        strict = True
        coerce = True

def validate_readings(path: str) -> pd.DataFrame:
    readings = pd.read_parquet(path)
    validated = ReadingContract.validate(readings, lazy=True)

    grain = ["pen_id", "sensor", "sensor_serial", "ts_utc"]
    duplicated = validated.duplicated(grain, keep=False)
    if duplicated.any():
        failures = validated.loc[duplicated, grain + ["value"]]
        failures.to_parquet("reports/ch18/01_contract_failures.parquet")
        raise ValueError(f"{duplicated.sum()} rows violate the readings grain")

    return validated
