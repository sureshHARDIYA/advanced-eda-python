# Extracted from chapters/1/chapter1.tex:961-965
# Label: lst:ch1-walk-collision
# Caption: Step 5: inspect a colliding key

key = readings.loc[dupes].iloc[0][candidate]
mask = (readings[candidate] == key.to_numpy()).all(axis=1)
print(readings[mask].sort_values("ingested_at"))
