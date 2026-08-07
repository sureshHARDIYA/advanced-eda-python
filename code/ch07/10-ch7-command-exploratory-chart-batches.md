<!-- Extracted from chapters/7/chapter7.tex:662-679 -->
<!-- Label: lst:ch7-command-exploratory-chart-batches -->
<!-- Caption: A command for exploratory chart batches -->

# .claude/commands/chart-batch.md
Produce exploratory charts for $ARGUMENTS. Speed over polish: these
are instruments, not artefacts.

Rules:
- Encode the primary quantity with position, not colour or area.
- Small multiples must use sharex and sharey. Never per-panel scales.
- Sequential data: viridis or magma. Never jet or rainbow.
- Diverging palettes only when a meaningful midpoint exists.
- Bar charts start at zero. Line charts need not.
- If sampling, state n and the seed in the title.
- Mark any incomplete trailing period per contracts/*.yaml freshness.

For each chart output the code and one sentence on what it would
show IF the pattern you expect is present. Do not claim what the
data shows: you have not seen the rendered figure.
