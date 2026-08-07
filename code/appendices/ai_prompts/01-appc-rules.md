<!-- Extracted from appendices/ai-prompts.tex:18-44 -->
<!-- Label: lst:appC-rules -->
<!-- Caption: AGENTS.md template -->

# <project>

## Data rules
# Only facts a competent stranger would get wrong. Date each one.
- <table>.<column> uses <value> as a sentinel. Never aggregate
  without masking. (2026-03-01)
- <table> grain is (<cols>). NOT (<obvious wrong guess>), because
  <reason>. See findings/<file>.md. (2026-03-01)
- <table>.<column> changed units on <date>. No flag exists.
- The last <n> days of <table> are always incomplete because <reason>.

## Analysis rules
- Never call .mean() until sentinels are masked and the measurement
  scale is confirmed in the contract.
- Every join is followed by a row-count assertion. State the expected
  cardinality before writing it.
- Findings go in findings/ as one dated file with the query that
  produced them. A finding without a query is a guess.

## Boundaries
- Never write to data/raw/.
- Never delete files. Propose deletions; a human executes them.
- Do not install packages. Propose them in a comment.
- If a step produces an unexpected result, report it and STOP. Do not
  work around it.
