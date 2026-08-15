<!-- Intake pass (Appendix (ai-prompts)) -->

Run the intake pass on the table named in $ARGUMENTS.

1. Shape, dtypes, memory. Flag object-dtype columns as findings.
2. Print earliest, random, and latest rows.
3. Test the grain stated in the contract. If none exists, list the
   candidate keys you tested and STOP; do not pick one.
4. Column profile: null %, distinct %, sentinels, exact zeros.
5. Null rate by the largest categorical column.

Report each observation with its count and its query.
Do NOT state what a column means. Do NOT classify a value as an
error. Do NOT deduplicate anything.
