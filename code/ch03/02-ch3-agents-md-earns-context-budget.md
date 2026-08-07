<!-- Extracted from chapters/3/chapter3.tex:202-231 -->
<!-- Label: lst:ch3-agents-md-earns-context-budget -->
<!-- Caption: An AGENTS.md that earns its context budget -->

# seaops-eda

## Data rules
- readings.value uses -9999 as a failed-sensor sentinel. Never aggregate
  without masking it. There is no null; the sentinel IS the null.
- readings grain is (pen_id, sensor, sensor_serial, ts_utc). NOT
  (pen_id, sensor, ts_utc): pens refitted after 2024-06 carry two
  sensors of the same type.
- feed_events.ts_local is wall-clock local time with NO offset. Sites
  NO-TR and NO-MR observe DST. Never compare to readings.ts_utc
  without converting via sites.tz.
- feed_events.qty_g is grams before 2025-02-14 and kilograms after,
  with a two-week overlap. There is no flag. See contracts/feed.yaml.
- The last 3 days of feed_events are always incomplete (tablet sync).
  Exclude them from any trend or label them on the chart.

## Analysis rules
- Never use .mean() on a column until sentinels are masked and the
  measurement scale is confirmed in the contract.
- Any join must be followed by a row-count assertion. State the
  expected cardinality before writing the join.
- Findings go in findings/ as one dated file with the query that
  produced them. A finding without a reproducible query is a guess.

## Boundaries
- Never write to data/raw/.
- Never delete files. Propose deletions; a human executes them.
- Do not install packages. Propose them in a comment.
