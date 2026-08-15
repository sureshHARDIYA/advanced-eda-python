# Quantile method changes the answer on small groups
# Chapter 6, listing lst:ch6-quantile-method-changes-answer-small

small = pd.Series([1, 2, 3, 4, 100])

for method in ["linear", "lower", "higher", "nearest", "midpoint"]:
    print(f"{method:>9}: p90 = {small.quantile(0.9, interpolation=method)}")

# Report the method alongside any quantile you publish. Two analysts
# using different defaults will disagree and neither will be wrong,
# which is a uniquely frustrating meeting to sit through.
