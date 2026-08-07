# Extracted from chapters/5/chapter5.tex:610-628
# Label: lst:ch5-cleaning-pipeline-order-encoded
# Caption: A cleaning pipeline with the order encoded

def clean_readings(raw: pd.DataFrame) -> pd.DataFrame:
    """The full pipeline, in the order the chapter argues for.

    Written as a sequence of named steps so that the ledger reads as a
    narrative and any step can be disabled to test its effect on a
    conclusion.
    """
    df = raw
    df = normalise_types(df)          # 1. structural
    df = to_utc(df, "ts_local", "tz") # 1. structural
    df = mask_sentinels(df)           # 2. sentinels
    df = dedupe_redelivery(           # 3. dedupe
        df, key=["pen_id", "sensor", "sensor_serial", "ts_utc"],
        payload=["value"], order_by="ingested_at",
    )
    df = flag_out_of_range(df)        # 4. validity
    return df
