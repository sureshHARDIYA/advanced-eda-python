<!-- Extracted from chapters/12/chapter12.tex:420-443 -->
<!-- Label: lst:ch11-command-audits-rather-than-generates -->
<!-- Caption: A command that audits rather than generates -->

# .claude/commands/leakage-audit.md
Audit the features in $ARGUMENTS for leakage. Do not add features.

For each feature, answer in this order:
1. What is the decision time for this prediction? If it is not
   stated in the request, STOP and ask. Without it, leakage cannot
   be assessed at all.
2. Does computing this feature use any event with event time after
   the decision time? Quote the code.
3. Does it use any record whose INGESTION time is after the decision
   time? This is the violation that looks causal and is not.
4. Is the feature a consequence of the target rather than a cause?
   State the causal direction you assume and why.
5. Is any transform (scaler, imputer, encoder) fitted outside the
   training split?
6. If the split is by row, does any feature aggregate over an entity
   that appears on both sides?

Report each as PASS, FAIL, or NEEDS-DOMAIN-INPUT. Prefer
NEEDS-DOMAIN-INPUT: you do not know the causal direction between
operational variables, and guessing it is how leaked features get
approved.
