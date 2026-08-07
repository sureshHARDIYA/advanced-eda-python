# Extracted from chapters/10/chapter10.tex:328-346
# Label: lst:ch9-cohort-table-by-age-not
# Caption: Cohort table by age, not by calendar date

def cohort_table(df, entity, ts, value, cohort_freq="M", age_freq="D"):
    """Rows are cohorts, columns are age since cohort start.

    Aligning on AGE rather than calendar date is the whole point: it
    lets you compare a pen in its 30th day against another pen in its
    30th day, rather than comparing January against June.
    """
    first = df.groupby(entity, observed=True)[ts].min().rename("start")
    d = df.merge(first, left_on=entity, right_index=True)
    d["cohort"] = d["start"].dt.to_period(cohort_freq)
    d["age"] = (d[ts] - d["start"]).dt.days

    return (d.pivot_table(index="cohort", columns="age",
                          values=value, aggfunc="median"))

print(cohort_table(readings_wide, "pen_id", "ts_utc", "growth_rate")
      .iloc[:, :10])
