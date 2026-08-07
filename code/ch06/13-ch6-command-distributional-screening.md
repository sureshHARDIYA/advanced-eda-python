<!-- Extracted from chapters/6/chapter6.tex:798-817 -->
<!-- Label: lst:ch6-command-distributional-screening -->
<!-- Caption: A command for distributional screening -->

# .claude/commands/dist-screen.md
Screen every numeric column in $ARGUMENTS and report shape evidence.
Do not interpret business meaning.

For each column, and separately per sensor where the contract says
ranges differ by sensor, report:
1. n, mean, median, sd, 1.4826*MAD, and the sd_to_mad ratio.
2. Quantiles at 1/5/25/50/75/95/99 and both tail-to-IQR ratios,
   with 1.86 noted as the Gaussian reference.
3. Freedman-Diaconis and Scott bin widths, and flag disagreement
   greater than 2x as evidence of heavy tails.
4. Largest ECDF gap, as a multimodality screen.
5. Proportion of exact zeros and of values at the reported min/max
   (a spike at a boundary is usually clipping, not distribution).

Rank columns by sd_to_mad descending. State for each whether
classical statistics are safe to use. Do NOT propose transforms and
do NOT explain why a distribution has its shape.
