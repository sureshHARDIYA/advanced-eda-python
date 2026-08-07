<!-- Extracted from chapters/14/chapter14.tex:420-439 -->
<!-- Label: lst:ch13-command-translating-not-deciding -->
<!-- Caption: A command for translating, not deciding -->

# .claude/commands/scale-translate.md
Translate the pandas operation in $ARGUMENTS to DuckDB SQL and to a
Polars lazy pipeline. Do not recommend an engine.

Requirements:
- DuckDB version must use read_parquet with hive_partitioning where
  the dataset is partitioned, and push every filter into the WHERE
  clause rather than filtering after aggregation.
- Polars version must be lazy (scan_parquet, not read_parquet) and
  must print explain(optimized=True) before collect().
- State which columns each version reads. If it is all of them,
  say so explicitly: that is usually the performance bug.
- Flag any operation requiring a full shuffle (high-cardinality
  group-by, exact median, sort, join on a non-partition key).

Do NOT suggest Dask or Spark. You do not know the machine, the RAM,
or the cluster situation, and distribution has fixed costs that only
a human who knows the environment can weigh.
