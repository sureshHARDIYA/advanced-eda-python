<!-- Extracted from chapters/17/chapter17.tex:401-421 -->
<!-- Label: lst:ch17-report-command -->
<!-- Caption: A command for drafting the findings document -->

# .claude/commands/draft-findings.md
Draft a findings document from the entries in findings/ for
$ARGUMENTS. Use the template in code/ch17/findings-template.md.

Rules:
- Use ONLY findings that exist in findings/ with a reproducible
  query. If a claim has no query, omit it and list it as
  UNSUPPORTED at the end.
- Every number must appear in a findings entry. Do not compute
  anything new and do not round differently from the source.
- Populate 'What we cannot say' from the limitations recorded in
  the findings entries. If that section would be empty, stop: an
  analysis with no stated limits has not been finished.
- Distinguish 'no evidence of an effect' from 'evidence of no
  effect'. Use the second only where an interval excludes effects
  above the stated threshold.
- No causal verbs for observational findings.
- Leave the Recommendation section as a TODO. That is the analyst's
  judgement and the assistant does not know the decision's cost.
