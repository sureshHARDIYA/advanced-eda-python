<!-- Relationship screen without conclusions (Appendix (ai-prompts)) -->

Screen relationships among the numeric columns of $ARGUMENTS.

For every pair with n >= 500:
1. Pearson, Spearman, and their difference (nonlinearity).
2. Pearson with the extreme 0.5% of each variable removed, and the
   drop (fragility).
3. n.

For the five strongest by |Spearman|, run the Simpson check against
the main grouping column and report any sign disagreement.

Use ONLY associative language: 'is associated with', 'varies with'.
Never 'causes', 'drives', 'leads to', 'impact of'.
State the total number of pairs tested.
Do not rank by interestingness; rank by |Spearman|.
