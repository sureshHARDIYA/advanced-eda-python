<!-- Extracted from chapters/17/chapter17.tex:209-246 -->
<!-- Label: lst:ch17-findings-template -->
<!-- Caption: The findings document structure -->

# Automated feeding: evidence review
Date: 2026-03-18   Analyst: S. Mukhiya
Data: seaops as of 2026-03-15 (readings a3f21c9e, feed 77b0d412)
Code: commit 4e91a2c   Seed: 20260301

## Recommendation
Do not expand on the basis of this pilot. Run a randomised
deployment at 6 older sites for 6 months before deciding.

## What we found
1. The 11% figure is an artefact of a units change (g -> kg,
   2025-02-14) affecting the pre-pilot baseline. Corrected: 4.5%.
2. The corrected 4.5% is confounded with site age. The pilot ran at
   the 4 newest sites; 2 of 4 improved within-site.
3. Holding site age constant, the effect in older sites is 1.7%
   (95% CI: -4.6% to +5.8%), below the 4% payback threshold and
   not distinguishable from zero.

## What we cannot say
- Whether automated feeding works at older sites. The pilot design
  cannot answer this; it is not evidence of absence.
- Whether the 2 improving sites improved BECAUSE of automation.

## Assumptions
- FCR uses corrected feed kg; see cleaning-ledger.jsonl.
- Last 3 days excluded (median arrival lag 4.1h, p10 completeness
  99.5% at 3 days).
- Site age from pens.commissioned_at, not the sites table, which is
  overwritten in place and has no history.

## How to reproduce
make findings   # runs tests, rebuilds, regenerates every figure
```

## Evidence
[each numbered finding above, with its query and output]
