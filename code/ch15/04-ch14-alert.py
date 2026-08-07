# Extracted from chapters/15/chapter15.tex:261-287
# Label: lst:ch14-alert
# Caption: An alert carrying enough context to act on

def format_alert(table: str, check: str, result: dict,
                 contract_clause: str, runbook: str) -> str:
    """An alert message with everything the reader needs to decide.

    Four things, and all four matter: what changed, how much, what it
    means, and what to do. An alert missing the fourth becomes a
    message that someone else will look into, which means nobody will.
    """
    return (
        f"[{result['status']}] {table}: {check}\n"
        f"  observed : {result.get('median_cur')} "
        f"(reference {result.get('median_ref')})\n"
        f"  magnitude: KS={result.get('ks')}, "
        f"shift={result.get('median_shift_mads')} MADs\n"
        f"  expected : {contract_clause}\n"
        f"  next     : {runbook}\n"
    )

print(format_alert(
    table="readings",
    check="oxygen distribution drift",
    result=drift_report(ref_oxygen, cur_oxygen),
    contract_clause="contracts/readings.yaml: oxygen range [0, 20]",
    runbook="findings/runbooks/oxygen-drift.md",
))
