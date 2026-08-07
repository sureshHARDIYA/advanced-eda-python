<!-- Extracted from chapters/3/chapter3.tex:266-284 -->
<!-- Label: lst:ch3-command-chapter-1-intake-pass -->
<!-- Caption: A command for the Chapter 1 intake pass -->

# .claude/commands/intake.md
Run the standard intake pass on the table named in $ARGUMENTS.

Steps, in order, stopping to report if any step surprises you:
1. Load ONLY the columns listed in the table's contract file.
2. Report shape, dtypes, and memory. Flag any object-dtype column
   as a finding (pandas 3.0 gives real strings the str dtype).
3. Test the contract's stated grain with duplicated(keep=False).
   If violated, classify each violation as redelivery (identical
   payload) or key-too-coarse (differing payload). Do not
   deduplicate. Report and stop.
4. Run src/seaops/profile.py::profile and show the table.
5. Compute null rate by site_id. Report the top 10.

Output: a findings/ draft with observation, evidence, and the exact
query for each item. Do not offer interpretations of business
meaning; that requires domain knowledge you do not have.
