<!-- Extracted from chapters/15/chapter15.tex:366-384 -->
<!-- Label: lst:ch14-monitoring-command -->
<!-- Caption: A command for implementing checks from a registry -->

# .claude/commands/build-checks.md
Implement the checks defined in checks/registry.yaml.

For each entry generate a function that:
1. Reads ONLY the columns the check needs.
2. Returns a dict with status, observed value, reference value,
   magnitude, and the contract clause from the registry.
3. Never raises on a data condition. Structural failures raise;
   statistical ones return a status. See Chapter 4.
4. Is deterministic given the same input and seed.

Also generate a pytest test per check that feeds it synthetic data
designed to TRIGGER it, proving the check can fire.

Do NOT choose thresholds. Read them from the registry. If an entry is
missing a threshold, list it as needing a human decision and explain
what the threshold would control.
