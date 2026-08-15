"""seaops — the deterministic, defect-switchable dataset from *Trust No Column*.

    from seaops import generate, DEFECTS
    tables = generate()                                     # all defects on
    clean  = generate(defects={d: False for d in DEFECTS})  # all off

The supporting modules are the book's own functions, packaged so later
chapters can import them rather than reprint them:

    seaops.clean          evidence-preserving cleaning steps (Chapter 5)
    seaops.contracts      contracts and the gate that enforces them (Ch. 4)
    seaops.profile        the first-pass profile that earns its keep (Ch. 1)
    seaops.relationships  association, confounding, interaction (Chapter 8)
    seaops.stats          effect sizes and block bootstrap intervals (Ch. 11)
    seaops.panel          the two analysis-ready shapes the chapters use
"""

from seaops.generate import DEFECTS, SEED, generate

__all__ = ["generate", "DEFECTS", "SEED"]
__version__ = "0.2.0"
