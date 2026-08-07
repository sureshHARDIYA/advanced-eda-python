<!-- Extracted from chapters/13/chapter13.tex:474-504 -->
<!-- Label: lst:ch12-command-profiling-non-numeric-columns -->
<!-- Caption: A command for profiling non-numeric columns -->

# .claude/commands/awkward-profile.md
Profile the non-numeric columns of $ARGUMENTS.

Categorical columns:
- cardinality, null rate, top-1 and top-5 share, entropy and
  normalised entropy, singleton level count.
- Flag any column with cardinality/n > 0.5 as a probable identifier
  rather than a category.

Text columns:
- length quantiles, exact-duplicate rate, leading/trailing whitespace
  rate, share all-uppercase, share containing digits, token count.
- If exact-duplicate rate > 30%, state that the column is effectively
  categorical and should be treated as such before any embedding.

Coordinates:
- Null Island count, out-of-range counts, axis-swap candidates,
  decimal-place median, largest duplicate cluster.

Two-identifier tables:
- degree distributions both directions, and whether the relationship
  is 1:1, 1:many, or many:many.

Rules:
- Do NOT run sentiment, topic modelling, or summarisation.
- Do NOT infer what a category means from its name.
- For any text field, state that leakage cannot be assessed without
  knowing WHEN the field is written relative to the decision time,
  and ask.
