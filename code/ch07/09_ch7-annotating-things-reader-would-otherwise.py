# Annotating the things a reader would otherwise ask about
# Chapter 7, listing lst:ch7-annotating-things-reader-would-otherwise

fig, ax = plt.subplots(figsize=(10, 4.5))
daily = (feed_events.set_index("ts_utc")["qty_kg"]
                    .resample("D").sum())
ax.plot(daily.index, daily.to_numpy(), lw=1, color="#31688e")

# 1. The units cutover from Chapter 5. Without this line, the step is
#    read as a change in feeding behaviour.
ax.axvline(pd.Timestamp("2025-02-14"), color="#d1495b", ls="--", lw=1)
ax.annotate("units g -> kg\n(corrected, see ledger)",
            xy=(pd.Timestamp("2025-02-14"), daily.max() * 0.9),
            fontsize=8, color="#d1495b")

# 2. The incomplete tail from Chapter 1. Shading it stops the reader
#    concluding that feeding collapsed last week.
cutoff = daily.index.max() - pd.Timedelta("3D")
ax.axvspan(cutoff, daily.index.max(), color="grey", alpha=0.25)
ax.annotate("incomplete\n(late tablet sync)", xy=(cutoff, daily.max() * 0.5),
            fontsize=8, color="dimgrey")

ax.set_title("Daily feed volume is stable after unit correction; "
             "last 3 days incomplete")
ax.set_ylabel("kg per day")
