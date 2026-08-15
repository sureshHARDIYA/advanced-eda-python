# Bin widths by two rules
# Appendix (python-recipes), listing lst:appD-bins

def bin_widths(s):
    """Freedman-Diaconis and Scott. Disagreement indicates heavy tails."""
    s = s.dropna(); n = len(s)
    iqr = s.quantile(0.75) - s.quantile(0.25)
    return {"fd": 2 * iqr / n ** (1 / 3),
            "scott": 3.49 * s.std() / n ** (1 / 3)}
