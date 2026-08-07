<!-- Extracted from chapters/5/chapter5.tex:717-736 -->
<!-- Label: lst:ch5-command-detects-but-never-treats -->
<!-- Caption: A command that detects but never treats -->

# .claude/commands/cleaning-scan.md
Scan the table in $ARGUMENTS for cleaning candidates. REPORT ONLY.
Do not modify data. Do not propose dropping rows.

Report, with counts and percentages:
1. Values matching sentinels listed in the table's contract.
2. Values outside contracted ranges, per sensor where applicable.
3. Exact-zero counts in measurement columns (possible failed reads).
4. Duplicate key groups, split into identical-payload and
   differing-payload as in Chapter 1.
5. Step changes in the weekly median exceeding a factor of 3,
   with the log10 ratio (candidate unit changes).
6. Missing-rate spread across site_id, sensor, and quality_flag.

For each finding state: observation, count, and what a human must
decide. Do not state what the value 'should' be. You do not know
whether an extreme reading is a broken sensor or a real event, and
guessing wrong destroys evidence.
