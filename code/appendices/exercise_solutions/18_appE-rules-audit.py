# Counting unenforced facts in the rules file
# Appendix (exercise-solutions), listing lst:appE-rules-audit

import re
from pathlib import Path

def audit_rules(rules_path="AGENTS.md", checks_dir="checks"):
    """Every FACT deserves an enforcing check; every ASPIRATION
    deserves honesty about being one."""
    lines = Path(rules_path).read_text().splitlines()
    facts = [l for l in lines if l.strip().startswith("FACT:")]
    aspirations = [l for l in lines
                   if l.strip().startswith("ASPIRATION:")]

    check_text = " ".join(p.read_text()
                          for p in Path(checks_dir).glob("*.py"))
    unenforced = []
    for f in facts:
        # Crude but honest: does any table/column named in the FACT
        # appear anywhere in the checks?
        tokens = re.findall(r"[a-z_]+\.[a-z_]+|\b[a-z_]{4,}\b", f.lower())
        if not any(t in check_text for t in tokens):
            unenforced.append(f)

    print(f"facts: {len(facts)}  aspirations: {len(aspirations)}")
    print(f"unenforced facts: {len(unenforced)}")
    for f in unenforced:
        print("  ", f.strip())

audit_rules()
