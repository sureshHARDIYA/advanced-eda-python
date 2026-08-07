<!-- Extracted from chapters/1/chapter1.tex:999-1013 -->
<!-- Label: lst:ch1-intake-command -->
<!-- Caption: A command for the intake pass -->

# .claude/commands/intake.md
Run the intake pass on the table named in $ARGUMENTS.

1. Shape, dtypes, memory. Flag any object-dtype column as a finding.
2. Print the stratified peek: earliest, random, latest rows.
3. Test the grain stated in the contract. If none exists, list the
   candidate keys you tested and STOP; do not pick one.
4. Column profile: null %, distinct %, sentinels, exact zeros.
5. Null rate by the largest categorical column.

Report observations with counts and the query that produced each.
Do NOT state what a column means, do NOT classify a value as an
error, and do NOT deduplicate anything.
