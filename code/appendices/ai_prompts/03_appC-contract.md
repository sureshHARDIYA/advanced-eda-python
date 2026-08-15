<!-- Contract drafting (Appendix (ai-prompts)) -->

Draft a contract for $ARGUMENTS following contracts/readings.yaml.

Label each item DERIVED (a fact about the sample):
- observed types, nullability, distinct values for low-cardinality
- candidate keys unique across all rows
- observed min/max per numeric column, per subtype where applicable
- daily row counts with 5th and 95th percentiles

Mark these ASK-HUMAN and leave blank (claims about the world that
the sample cannot settle):
- which candidate key is the actual grain
- whether an observed range is a constraint or a sample accident
- which values are sentinels rather than measurements
- the owner
- whether the dimension has history

Do not write to contracts/. Output for review.
