# Extracted from chapters/2/chapter2.tex:343-347
# Label: lst:ch2-pairing-notebooks-reviewable-text
# Caption: Pairing notebooks with reviewable text

uv add --dev jupytext nbstripout
nbstripout --install                 # strip outputs on commit
jupytext --set-formats ipynb,py:percent notebooks/01-intake.ipynb
