# Extracted from chapters/18/chapter18.tex:278-288
# Label: lst:ch18-effect-table
# Caption: Writing the final effect table

effect_rows = [
    {"analysis": "vendor_replication", "gain_pct": 11.1, "clears_threshold": True},
    {"analysis": "units_corrected", "gain_pct": 4.5, "clears_threshold": True},
    {"analysis": "site_age_conditioned", "gain_pct": 1.2, "clears_threshold": False},
]

effect = pd.DataFrame(effect_rows)
effect["threshold_pct"] = 4.0
effect.to_parquet("reports/ch18/06_effect_estimates.parquet")
