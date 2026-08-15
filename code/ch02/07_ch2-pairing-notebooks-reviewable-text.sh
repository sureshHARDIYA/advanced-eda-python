# Pairing notebooks with reviewable text
# Chapter 2, listing lst:ch2-pairing-notebooks-reviewable-text

uv add --dev jupytext nbstripout
nbstripout --install                 # strip outputs on commit
jupytext --set-formats ipynb,py:percent notebooks/01-intake.ipynb
