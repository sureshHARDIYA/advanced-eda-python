<!-- Extracted from chapters/14/chapter14.tex:90-105 -->
<!-- Label: lst:ch13-partitioned-layout-trade-off -->
<!-- Caption: Partitioned layout, and its trade-off -->

data/processed/readings/
  site_id=NO-TR/
    month=2025-01/part-0.parquet
    month=2025-02/part-0.parquet
  site_id=NO-VE/
    month=2025-01/part-0.parquet

# Partition on the columns you filter by most, usually time and one
# entity dimension. Two levels is almost always enough.
#
# Over-partitioning is a real failure mode: partitioning by day AND
# pen gives 800 * 1000 directories holding a few kilobytes each, and
# the engine spends its time listing files rather than reading them.
# Aim for partitions of at least ~100 MB.
