<!-- Extracted from appendices/ai-prompts.tex:167-181 -->
<!-- Label: lst:appC-report -->
<!-- Caption: Findings document draft -->

Draft a findings document from findings/ for $ARGUMENTS.

- Use ONLY findings with a reproducible query. List any claim
  without one as UNSUPPORTED at the end.
- Every number must appear in a findings entry. Compute nothing new.
- Populate 'What we cannot say' from recorded limitations. If it
  would be empty, STOP: an analysis with no stated limits is not
  finished.
- Distinguish 'no evidence of an effect' from 'evidence of no
  effect'. Use the second only where the interval excludes effects
  above the stated threshold.
- No causal verbs for observational findings.
- Leave Recommendation as TODO. That is the analyst's judgement.
