<!-- Extracted from chapters/4/chapter4.tex:65-101 -->
<!-- Label: lst:ch4-contract-readings-table -->
<!-- Caption: A contract for the \texttt{readings} table -->

# contracts/readings.yaml
table: readings
owner: platform-telemetry@example.com     # a person, not a team alias
updated: 2026-03-01

grain: [pen_id, sensor, sensor_serial, ts_utc]
# sensor_serial was added 2026-03-01 after discovering that pens
# refitted post-2024-06 carry two sensors of the same type. Analyses
# written before that date silently averaged the pair. See
# findings/2026-03-grain.md.

columns:
  site_id:
    scale: nominal
    meaning: Farming site. Foreign key to sites.site_id.
    nullable: false
  value:
    scale: ratio
    meaning: Sensor reading in the sensor's native unit.
    nullable: true
    sentinels: [-9999, -999]      # failed read; NOT a measurement
    range: {temperature: [-2, 30], oxygen: [0, 20], salinity: [0, 40]}
  quality_flag:
    scale: ordinal
    categories: [bad, suspect, good]   # ordered; mean is meaningless
  ts_utc:
    scale: interval
    meaning: Measurement instant, UTC. Not ingestion time.

freshness:
  column: ts_utc
  max_lag: 2h        # alert if the newest row is older than this

volume:
  expected_daily_rows: [95_000, 130_000]   # from 90 clean days
