<!-- Extracted from chapters/8/chapter8.tex:527-549 -->
<!-- Label: lst:ch8-command-screens-without-concluding -->
<!-- Caption: A command that screens without concluding -->

# .claude/commands/relationship-screen.md
Screen relationships among the numeric columns of $ARGUMENTS.

For every pair with n >= 500 report:
1. Pearson, Spearman, and their difference (nonlinearity indicator).
2. Pearson recomputed with the extreme 0.5% of each variable removed,
   and the drop (fragility indicator).
3. n, so the reader can judge what the coefficient rests on.

Then, for the five strongest pairs by |Spearman|, run the Simpson
check against site_id and report any sign disagreement between the
pooled slope and the within-site slopes.

Rules:
- Use ONLY associative language: 'is associated with', 'varies with'.
- Never write 'causes', 'drives', 'leads to', 'because of', or
  'impact of'.
- State the number of pairs tested, so multiple comparisons are
  visible to the reader.
- Do not rank findings by interestingness. Rank by |Spearman| and let
  a human decide what matters.
