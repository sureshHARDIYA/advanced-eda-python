<!-- Extracted from chapters/4/chapter4.tex:375-388 -->
<!-- Label: lst:ch4-recording-absence-history-contract -->
<!-- Caption: Recording the absence of history in the contract -->

# contracts/sites.yaml
table: sites
grain: [site_id]

history: none
# WARNING: this dimension is overwritten in place. There are no
# valid_from/valid_to columns. Joining sites to any historical fact
# table attributes past events to present attributes.
#
# Region changed for NO-TR on 2025-04-11 and NO-VE on 2024-09-02
# (source: platform-telemetry change log). Any region-level trend
# spanning those dates compares different populations.
