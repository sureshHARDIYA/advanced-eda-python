# Extracted from chapters/18/chapter18.tex:179-207
# Label: lst:ch18-cleaning-ledger
# Caption: Cleaning readings while preserving evidence

import numpy as np

def clean_readings(readings: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    cleaned = readings.copy()
    ledger_rows = []

    sentinel = cleaned["value"].eq(-9999)
    cleaned["value_clean"] = cleaned["value"].mask(sentinel, np.nan)
    cleaned["defect_sentinel"] = sentinel

    for row in cleaned.loc[sentinel, ["site_id", "pen_id", "sensor", "ts_utc"]].itertuples():
        ledger_rows.append({
            "table": "readings",
            "pen_id": row.pen_id,
            "ts_utc": row.ts_utc,
            "defect": "sentinel",
            "action": "masked value_clean; preserved raw value",
            "reason": "sensor failure code -9999 is not a measurement",
        })

    grain = ["pen_id", "sensor", "sensor_serial", "ts_utc"]
    redelivered = cleaned.duplicated(grain + ["value"], keep="first")
    cleaned["defect_redelivery"] = redelivered

    ledger = pd.DataFrame(ledger_rows)
    ledger.to_parquet("reports/ch18/03_cleaning_ledger.parquet")
    return cleaned.loc[~redelivered].copy(), ledger
