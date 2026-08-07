# Extracted from chapters/1/chapter1.tex:865-876
# Label: lst:ch1-chained-assignment-silently-useless-before
# Caption: Chained assignment: silently useless before, an error now

# In pandas 2.x this emitted SettingWithCopyWarning and often did
# nothing at all. In 3.0 it raises. That is an improvement: a loud
# failure beats a silent no-op you discover three weeks later.
try:
    readings[readings["value"] < 0]["value"] = pd.NA
except Exception as exc:
    print(type(exc).__name__, exc)

# The correct form, which was always the correct form:
readings.loc[readings["value"] < 0, "value"] = pd.NA
