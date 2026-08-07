# Extracted from chapters/15/chapter15.tex:186-215
# Label: lst:ch14-drift-report
# Caption: Drift detection using effect size, not significance

import numpy as np
from scipy import stats

def drift_report(reference: pd.Series, current: pd.Series,
                 ks_warn=0.10, ks_alert=0.20) -> dict:
    """Compare two samples with KS distance and robust shift.

    Thresholds are on the STATISTIC, never on the p-value: at large n
    every difference is significant and the p-value carries no
    information about whether anyone should care.
    """
    r = reference.dropna()
    c = current.dropna()
    if len(r) < 100 or len(c) < 100:
        return {"status": "INSUFFICIENT_DATA", "n_ref": len(r), "n_cur": len(c)}

    ks = float(stats.ks_2samp(r, c).statistic)
    med_r, med_c = r.median(), c.median()
    mad_r = 1.4826 * (r - med_r).abs().median()
    shift_mads = float((med_c - med_r) / mad_r) if mad_r else np.nan

    status = ("ALERT" if ks >= ks_alert else
              "WARN" if ks >= ks_warn else "OK")
    return {"status": status, "ks": round(ks, 4),
            "median_shift_mads": round(shift_mads, 3),
            "median_ref": round(float(med_r), 4),
            "median_cur": round(float(med_c), 4),
            "n_ref": len(r), "n_cur": len(c)}
