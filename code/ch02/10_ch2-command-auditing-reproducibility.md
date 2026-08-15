<!-- A command for auditing reproducibility (Chapter 2) -->

# .claude/commands/repro-audit.md
Audit this repository against the four reproducibility inputs and
report gaps. Do not fix anything; report only.

For each input, state PINNED or UNPINNED with evidence:
1. H_data  - are raw files immutable and hashed in a manifest?
2. H_code  - are analysis functions in src/ and committed, or
             defined inside notebook cells?
3. H_env   - is there a committed lockfile, not just pyproject.toml?
4. seed    - is a seed set in every notebook that samples or shuffles?

Then list every notebook that fails 'restart and run all' when
executed with a fresh kernel, with the first failing cell.

Output a table. Do not modify files. Do not add packages.
