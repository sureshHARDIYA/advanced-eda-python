<!-- A command for choosing and running a test (Chapter 12) -->

# .claude/commands/run-test.md
Run a hypothesis test for the comparison in $ARGUMENTS.

Before computing anything, state:
1. The unit of observation, and why observations are independent
   at that grain. If they are not (time series, repeated pens),
   aggregate first and say to what grain.
2. How many comparisons this session has run, including this one.
3. The minimum effect that would change a decision, in measurement
   units, from the analysis notes -- or STOP and ask for it.

Then:
4. Run the parametric test, its rank-based cousin, and a permutation
   test (seed from the notebook preamble). Report all three p-values
   and the effect size with a bootstrap interval.
5. If the tests disagree, say which assumption is likely driving the
   disagreement and show the QQ-plot before any conclusion.

Rules:
- Never report a p-value without n, the effect size, and the
  comparison count.
- Never conclude 'no effect' from a large p-value; report the
  interval and what effect sizes it rules out.
