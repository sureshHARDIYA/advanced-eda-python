<!-- Extracted from chapters/11/chapter11.tex:493-514 -->
<!-- Label: lst:ch10-command-uncertainty-quantification -->
<!-- Caption: A command for uncertainty quantification -->

# .claude/commands/uncertainty.md
Quantify uncertainty for the comparison in $ARGUMENTS.

Report, in this order:
1. n for each group, and the statistic being compared.
2. A percentile bootstrap interval for the difference (B=2000,
   seed from the notebook preamble). Use a BLOCK bootstrap if the
   data is a time series; state which you used and why.
3. Effect size: absolute difference, relative difference, and the
   robust standardised effect using pooled scaled MAD.
4. How many comparisons were run in total to reach this one, and
   the BH-adjusted threshold at q=0.10.

Rules:
- Lead with the interval, not a p-value.
- Never write 'significant' without also giving the absolute effect
  in the units of the measurement.
- If n < 30 in either group, say the bootstrap is unreliable and stop.
- Do not state whether the effect matters. That requires the decision
  threshold, which is not in the data.
