<!-- Uncertainty quantification (Appendix (ai-prompts)) -->

Quantify uncertainty for the comparison in $ARGUMENTS.

1. n per group and the statistic compared.
2. Percentile bootstrap interval for the difference (B=2000, seed
   from the preamble). Use a BLOCK bootstrap for time series and
   state which you used.
3. Effect size: absolute, relative, and robust standardised.
4. How many comparisons were run to reach this one, and the
   BH-adjusted threshold at q=0.10.

Lead with the interval, not a p-value.
Never write 'significant' without the absolute effect in measurement
units.
If n < 30 in either group, say the bootstrap is unreliable and stop.
Do not state whether the effect matters; that needs the decision
threshold.
