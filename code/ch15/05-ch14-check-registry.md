<!-- Extracted from chapters/15/chapter15.tex:321-345 -->
<!-- Label: lst:ch14-check-registry -->
<!-- Caption: A registry that makes silent checks visible -->

# checks/registry.yaml
- id: readings-freshness
  table: readings
  type: freshness
  threshold: 2h
  severity: page
  owner: suresh.mukhiya@example.com
  runbook: findings/runbooks/readings-stale.md
  last_fired: 2026-02-11        # updated automatically by the runner
  last_passed: 2026-03-04

- id: readings-oxygen-drift
  table: readings
  type: distribution
  column: value
  filter: "sensor = 'oxygen'"
  ks_warn: 0.10
  ks_alert: 0.20
  severity: notify
  owner: suresh.mukhiya@example.com
  runbook: findings/runbooks/oxygen-drift.md
  last_fired: null              # never fired: verify it CAN fire
  last_passed: 2026-03-04
