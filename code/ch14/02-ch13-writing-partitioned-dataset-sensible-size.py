# Extracted from chapters/14/chapter14.tex:109-132
# Label: lst:ch13-writing-partitioned-dataset-sensible-size
# Caption: Writing a partitioned dataset with a sensible size target

import pyarrow.dataset as ds
import pyarrow as pa

def write_partitioned(df, path, partition_cols, target_mb=128):
    """Write Parquet partitioned for query, not for tidiness.

    max_rows_per_file keeps individual files near the target size.
    Files far below it multiply metadata overhead; files far above it
    reduce the parallelism the engine can extract.
    """
    bytes_per_row = max(df.memory_usage(deep=True).sum() / max(len(df), 1), 1)
    rows_per_file = int(target_mb * 1024**2 / bytes_per_row)

    ds.write_dataset(
        pa.Table.from_pandas(df, preserve_index=False),
        base_dir=path, format="parquet",
        partitioning=ds.partitioning(
            pa.schema([(c, pa.string()) for c in partition_cols]),
            flavor="hive"),
        max_rows_per_file=rows_per_file,
        existing_data_behavior="overwrite_or_ignore",
    )
