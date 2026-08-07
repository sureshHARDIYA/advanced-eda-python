# Extracted from chapters/6/chapter6.tex:450-459
# Label: lst:ch6-quantile-method-changes-answer-small
# Caption: Quantile method changes the answer on small groups

small = pd.Series([1, 2, 3, 4, 100])

for method in ["linear", "lower", "higher", "nearest", "midpoint"]:
    print(f"{method:>9}: p90 = {small.quantile(0.9, interpolation=method)}")

# Report the method alongside any quantile you publish. Two analysts
# using different defaults will disagree and neither will be wrong,
# which is a uniquely frustrating meeting to sit through.
