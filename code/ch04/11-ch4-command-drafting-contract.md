<!-- Extracted from chapters/4/chapter4.tex:668-688 -->
<!-- Label: lst:ch4-command-drafting-contract -->
<!-- Caption: A command for drafting a contract -->

# .claude/commands/draft-contract.md
Draft a contract for the table in $ARGUMENTS following the format of
contracts/readings.yaml.

Derive from the data and label each item DERIVED:
- observed types and nullability
- observed distinct values for low-cardinality columns
- candidate keys (column sets unique across all rows)
- observed min/max per numeric column, per sensor where applicable
- daily row counts, with 5th and 95th percentiles

Mark these ASK-HUMAN and leave them blank:
- which candidate key is the actual grain
- whether an observed range is a real constraint or sample accident
- which values are sentinels rather than measurements
- the owner
- whether the dimension has history

Do not write to contracts/. Output for review.
