# The whole comparison in one screen
# Chapter 12, listing lst:ch12h-walkthrough-one-comparison

pw = (oxy.assign(week=oxy["ts_utc"].dt.to_period("W"))
        .groupby(["site_id", "pen_id", "week"], observed=True)["value"]
        .median().reset_index())
a = pw.query("site_id == 'NO-TR'")["value"]   # n = 412 pen-weeks
b = pw.query("site_id == 'NO-FI'")["value"]   # n = 388 pen-weeks

print(two_group_report(a, b))
# welch_t_p: 0.0011   rank_p: 0.0018   agree: True
# prob_superiority: 0.43   median_diff: -0.41

print(permutation_test(a, b))
# observed: -0.41   p: 0.0014

print(bootstrap_diff(a, b))          # Chapter 11's interval
# diff: -0.41   lo: -0.63   hi: -0.19   excludes_zero: True
