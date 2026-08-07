# Extracted from chapters/1/chapter1.tex:550-560
# Label: lst:ch1-distinguishing-redelivery-from-genuine-collisions
# Caption: Distinguishing redelivery from genuine collisions

grp = readings.groupby(candidate_key, observed=True)

# Identical payload under a repeated key means redelivery. A differing
# payload means the key is incomplete, and collapsing these rows would
# destroy information.
payload_varies = grp["value"].nunique(dropna=False).gt(1)

print(f"identical payloads (redelivery):      {(~payload_varies).sum():,}")
print(f"differing payloads (key too coarse):  {payload_varies.sum():,}")
