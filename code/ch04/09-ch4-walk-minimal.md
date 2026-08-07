<!-- Extracted from chapters/4/chapter4.tex:600-608 -->
<!-- Label: lst:ch4-walk-minimal -->
<!-- Caption: Step 1: the minimum viable contract -->

# contracts/readings.yaml
table: readings
owner: your.name@example.com
updated: 2026-03-01
grain: [pen_id, sensor, sensor_serial, ts_utc]
# Established in findings/2026-03-grain.md: refitted pens carry two
# sensors of the same type, so the obvious three-column key is wrong.
