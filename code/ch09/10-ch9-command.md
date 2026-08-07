<!-- Extracted from chapters/9/chapter9.tex:706-728 -->
<!-- Label: lst:ch9-command -->
<!-- Caption: A command for regression that reports rather than concludes -->

# .claude/commands/regression-report.md
Fit and diagnose a regression of $ARGUMENTS. Report only.

1. Plot first: scatter with LOWESS at frac = 0.1, 0.3, 0.7. State
   whether a straight line is defensible BEFORE fitting one.
2. Fit OLS. Report slope with its 95% interval and standard error.
   Report the p-value LAST, after the interval and the effect size.
3. Diagnostics: curvature, spread ratio across fitted quartiles,
   residual skew, max residual in MADs. State which assumption each
   number bears on.
4. Influence: max Cook's distance, and the slope refitted without
   that observation, with the percentage change.
5. If asked to predict: give BOTH the mean-response confidence
   interval and the new-observation prediction interval, labelled,
   and state which one answers the question that was asked.
6. Refuse any prediction outside the observed range of x. Say how far
   outside it falls, in units of the observed range.

Do NOT recommend a transformation, a model family, or dropping an
influential point. Those require knowing what the measurement means
and what the prediction is for.
