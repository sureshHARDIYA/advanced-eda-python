<!-- Extracted from chapters/10/chapter10.tex:487-509 -->
<!-- Label: lst:ch9-command-temporal-profiling -->
<!-- Caption: A command for temporal profiling -->

# .claude/commands/time-profile.md
Profile the temporal behaviour of $ARGUMENTS.

Before writing any code, state which column you believe is event time
and which is ingestion time, and why. If the table has only one
timestamp, say so and state that arrival lag cannot be measured.

Then report:
1. Arrival lag quantiles (50/90/95/99/99.9) if both times exist.
2. The completeness curve by age in days, with the p10 column.
3. Gaps: periods with no rows, per entity, against the expected
   calendar from contracts/.
4. Changepoints in the daily median, in MAD units, threshold 3.
5. Weekly and annual seasonal strength from an STL decomposition
   with robust=True.

Rules:
- Never use a centred rolling window without labelling it non-causal.
- Always exclude or mark the incomplete tail using the p10 curve.
- Do not interpret a changepoint. Report the date and the magnitude;
  whether it was a system change or a real one requires the change log.
