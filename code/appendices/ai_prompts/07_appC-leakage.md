<!-- Leakage audit (Appendix (ai-prompts)) -->

Audit the features in $ARGUMENTS for leakage. Do not add features.

1. What is the decision time? If unstated, STOP and ask. Without it
   leakage cannot be assessed at all.
2. Does the feature use any event AFTER the decision time?
3. Does it use any record whose INGESTION time is after it?
4. Is the feature a consequence of the target rather than a cause?
   State the causal direction you assume and why.
5. Is any transform fitted outside the training split?
6. If splitting by row, does any feature aggregate over an entity
   present on both sides?

Report PASS, FAIL, or NEEDS-DOMAIN-INPUT. Prefer the third: you do
not know the causal direction between operational variables.
