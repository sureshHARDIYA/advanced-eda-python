"""seaops — the deterministic, defect-switchable dataset from *Trust No Column*.

    from seaops import generate, DEFECTS
    tables = generate()                                     # all defects on
    clean  = generate(defects={d: False for d in DEFECTS})  # all off
"""

from seaops.generate import DEFECTS, SEED, generate

__all__ = ["generate", "DEFECTS", "SEED"]
__version__ = "0.1.0"
