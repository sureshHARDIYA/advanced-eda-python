# Extracted from appendices/seaops-dataset.tex:79-88
# Label: lst:appA-toggle
# Caption: Pricing a single defect

from seaops.generate import generate, DEFECTS

with_defect = generate()                              # everything on
without     = generate(defects={"units_drift": False})

# Run the same analysis over both and compare. The difference IS the
# cost of that defect for this particular question, which is a far more
# useful number than a generic data-quality score.
