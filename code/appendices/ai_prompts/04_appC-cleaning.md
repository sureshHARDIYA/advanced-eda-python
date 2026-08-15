<!-- Cleaning scan that never treats (Appendix (ai-prompts)) -->

Scan $ARGUMENTS for cleaning candidates. REPORT ONLY.
Do not modify data. Do not propose dropping rows.

With counts and percentages:
1. Values matching contracted sentinels.
2. Values outside contracted ranges.
3. Exact zeros in measurement columns.
4. Duplicate key groups, split into identical-payload and
   differing-payload.
5. Weekly median step changes above a factor of 3, with log10 ratio.
6. Missing-rate spread across each categorical.

For each: observation, count, and what a human must decide.
Do not state what a value 'should' be. You cannot distinguish a
broken sensor from a real extreme event, and guessing destroys
evidence.
