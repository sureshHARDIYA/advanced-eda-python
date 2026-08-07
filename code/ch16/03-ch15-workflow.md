<!-- Extracted from chapters/16/chapter16.tex:129-166 -->
<!-- Label: lst:ch15-workflow -->
<!-- Caption: An intake workflow with verification gates between steps -->

# .claude/skills/table-intake/SKILL.md

## Step 1: Structure. STOP after this step and wait.
Load only the columns in the contract. Report shape, dtypes, memory.
Flag object-dtype columns as findings (pandas 3.0 gives strings the
str dtype, so object means something unusual).
GATE: a human confirms the column list is what they expected.

## Step 2: Grain. STOP after this step and wait.
Test the contracted grain. If violated, classify each violation as
redelivery (identical payload) or key-too-coarse (differing payload).
Do NOT deduplicate.
GATE: a human confirms the grain or corrects the contract.

## Step 3: Profile.
Run src/seaops/profile.py. Report the table verbatim.
Compute missingness by site, by sensor, and by month.
GATE: none. This step cannot damage anything.

## Step 4: Completeness.
Build the expected entity-period index from the pens lifecycle
columns, not a naive cross product. Report gaps, and separate
scattered gaps from contiguous blocks.
GATE: none.

## Step 5: Draft findings.
Write one findings/ entry per observation, each with: observation,
the exact query, the count, and what a human must decide.
NEVER write an interpretation of business meaning.
GATE: a human reviews before anything is committed.

## Rules for every step
- Stop and ask if the contract is missing rather than inferring one.
- Never write to data/raw/.
- If a step produces an unexpected result, report it and stop.
  Do not proceed with a workaround.
