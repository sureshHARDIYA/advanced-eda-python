<!-- A command for honest model evaluation (Chapter 14) -->

# .claude/commands/evaluate-model.md
Evaluate the model in $ARGUMENTS.

Non-negotiables, in order:
1. State the deployment question: new time, new entities, or both.
   Choose the split to match, with the embargo from the arrival-lag
   profile. NEVER use random k-fold on temporal data.
2. Run the baseline suite first. Report every later result as gain
   over the best baseline, in target units, with fold spread.
3. Use the metric named in the analysis notes. If none is named,
   STOP and ask which mistakes cost more.
4. Slice errors by site, month, and every dimension flagged as
   suspicious in the findings file, with n per slice. Report the
   three worst adequately-supported slices.
5. List the 20 highest-loss rows for human reading. Do not
   summarise them; show them.

Rules:
- No ROC curves when positive rate < 10%; use precision-recall.
- Plot gain over baseline, never absolute score on a zoomed axis.
- 'The model is good' is not a sentence you produce. Report gains,
  spreads, slices, and leads; the verdict belongs to the humans.
