# The same model under two splits
# Appendix (exercise-solutions), listing lst:appE-split-gap

from sklearn.ensemble import GradientBoostingRegressor
from sklearn.model_selection import KFold

model = GradientBoostingRegressor(random_state=SEED)
X, y = pen_day[FEATURES], pen_day["growth_gpd"]

rand = []
for tr, te in KFold(5, shuffle=True, random_state=SEED).split(X):
    model.fit(X.iloc[tr], y.iloc[tr])
    rand.append((y.iloc[te] - model.predict(X.iloc[te])).abs().mean())

fwd = []
for tr, te in walk_forward(pen_day, "date"):
    model.fit(X.loc[tr], y.loc[tr])
    fwd.append((y.loc[te] - model.predict(X.loc[te])).abs().mean())

print(f"random 5-fold MAE:  {np.mean(rand):.2f}")
print(f"walk-forward MAE:   {np.mean(fwd):.2f}")
print(f"optimism gap:       {np.mean(fwd) - np.mean(rand):.2f} g/day")
