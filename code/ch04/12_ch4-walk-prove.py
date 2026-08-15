# Step 3: prove the contract can fail
# Chapter 4, listing lst:ch4-walk-prove

broken = pd.concat([clean_readings, clean_readings.head(1)])
try:
    ReadingsSchema.validate(broken, lazy=True)
    print("PROBLEM: the contract did not catch a duplicate")
except pa.errors.SchemaErrors as exc:
    print("good:", exc.failure_cases.iloc[0].to_dict())
