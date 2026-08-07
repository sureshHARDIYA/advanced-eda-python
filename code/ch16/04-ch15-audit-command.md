<!-- Extracted from chapters/16/chapter16.tex:274-293 -->
<!-- Label: lst:ch15-audit-command -->
<!-- Caption: Auditing the project's own agent configuration -->

# .claude/commands/agent-audit.md
Audit this repository's agent configuration. Report only.

1. AGENTS.md: list each line. Classify as FACT (a checkable claim
   about this data), RULE (a constraint on behaviour), or
   ASPIRATION (neither). Report the aspiration count: those lines
   consume context and change nothing.
2. For each FACT, state whether anything enforces it. Facts with no
   contract and no test will rot silently.
3. Undated claims: list them. A claim with no date cannot be aged.
4. Commands and skills: for each, does it state what the assistant
   should REFUSE to conclude? List those that do not.
5. Guardrails: is there a query wrapper with a row cap? Does it raise
   on truncation, or silently return capped results?
6. findings/: how many entries, and how many carry a reproducible
   query? Entries without one are assertions.

Do not fix anything. Do not add rules.
