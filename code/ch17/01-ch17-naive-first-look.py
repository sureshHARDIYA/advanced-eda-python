# Extracted from chapters/17/chapter17.tex:46-55
# Label: lst:ch17-naive-first-look
# Caption: The obvious first comparison, which is wrong

# Feed conversion ratio: kg of feed per kg of growth. Lower is better.
fcr = (joined.groupby("automated_feeding", observed=True)
             .apply(lambda g: g["feed_kg"].sum() / g["growth_kg"].sum()))

print(fcr)
# automated_feeding
# False    1.284
# True     1.142      -> an 11.1% improvement, matching the vendor
