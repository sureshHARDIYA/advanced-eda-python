# Step 5: inspect a colliding key
# Chapter 1, listing lst:ch1-walk-collision

key = readings.loc[dupes].iloc[0][candidate]
mask = (readings[candidate] == key.to_numpy()).all(axis=1)
print(readings[mask].sort_values("ingested_at"))
