"""Association, confounding, and interaction checks.

These are the Chapter 8 functions, packaged so later chapters can import them
rather than reprint them. The common theme: never report a single association
number without also reporting what happens to it when you condition on
something else.

    from seaops.relationships import (simpson_check, stratified_association,
                                      interaction_scan, partial_correlation)
"""

from __future__ import annotations

import numpy as np
import pandas as pd


def association(df: pd.DataFrame, a: str, b: str) -> pd.Series:
    """Pearson and Spearman together, because the gap is the signal.

    |pearson| well below |spearman| means a monotone but nonlinear
    relationship. |pearson| well above means a few extreme points are carrying
    the linear fit. Either way the scatter plot is mandatory.
    """
    sub = df[[a, b]].dropna()
    p = sub[a].corr(sub[b], method="pearson")
    s = sub[a].corr(sub[b], method="spearman")
    return pd.Series({"n": len(sub), "pearson": p, "spearman": s, "gap": s - p})


def simpson_check(df: pd.DataFrame, x: str, y: str, by: str,
                  min_n: int = 200) -> pd.DataFrame:
    """Compare the pooled slope against every within-group slope.

    A sign disagreement is Simpson's paradox, and it means the pooled number
    is describing between-group differences rather than the relationship you
    asked about.
    """
    sub = df[[x, y, by]].dropna()
    pooled = float(np.polyfit(sub[x], sub[y], 1)[0])

    rows = []
    for key, g in sub.groupby(by, observed=True):
        # A group where x never varies has no slope to compare. That is not a
        # failure, it is a group the treatment never reached, and silently
        # fitting it would return a meaningless number instead of saying so.
        if len(g) < min_n or g[x].nunique() < 2:
            continue
        rows.append({by: key, "n": len(g),
                     "slope": float(np.polyfit(g[x], g[y], 1)[0])})

    if not rows:
        raise ValueError(
            f"no group of {by!r} has at least {min_n} rows and variation in "
            f"{x!r}; there is nothing to compare against the pooled slope")

    out = pd.DataFrame(rows)
    out["pooled_slope"] = pooled
    out["sign_disagrees"] = np.sign(out["slope"]) != np.sign(pooled)
    return out


def stratified_association(df: pd.DataFrame, x: str, y: str, by: str,
                           bins: int | None = None,
                           min_n: int = 200) -> pd.DataFrame:
    """Association within strata of a candidate confounder.

    If the association collapses inside every stratum, the confounder was
    producing it. If it survives roughly unchanged, that particular
    explanation is ruled out -- others remain. `shrinkage` is the fraction of
    the overall association that disappears within the stratum.
    """
    sub = df[[x, y, by]].dropna()
    if bins is not None:
        sub = sub.assign(**{by: pd.qcut(sub[by], bins, duplicates="drop")})

    overall = sub[x].corr(sub[y], method="spearman")
    rows = []
    for key, g in sub.groupby(by, observed=True):
        if len(g) < min_n or g[x].nunique() < 2:
            continue
        rows.append({"stratum": str(key), "n": len(g),
                     "spearman": g[x].corr(g[y], method="spearman")})

    out = pd.DataFrame(rows)
    out["overall"] = overall
    out["shrinkage"] = 1 - (out["spearman"].abs() / abs(overall))
    return out


def interaction_scan(df: pd.DataFrame, x: str, y: str, z: str,
                     bins: int = 4, min_n: int = 200) -> pd.DataFrame:
    """Fit the x-y slope within each stratum of z.

    Substantial variation in the slope means reporting one number for the
    x-y relationship is a category error: the relationship is different for
    different values of z, and that IS the finding.
    """
    sub = df[[x, y, z]].dropna()
    sub = sub.assign(_stratum=pd.qcut(sub[z], bins, duplicates="drop"))
    rows = []
    for key, g in sub.groupby("_stratum", observed=True):
        if len(g) < min_n or g[x].nunique() < 2:
            continue
        rows.append({"stratum": str(key), "n": len(g),
                     "slope": float(np.polyfit(g[x], g[y], 1)[0])})
    out = pd.DataFrame(rows)
    out["slope_range"] = out["slope"].max() - out["slope"].min()
    return out


def partial_correlation(df: pd.DataFrame, x: str, y: str, z: str,
                        method: str = "spearman") -> pd.Series:
    """Association between x and y with the linear effect of z removed.

    Reports both, so the shrinkage is visible. A large drop means z explains
    the association; no drop rules z out as an explanation without
    establishing anything causal.
    """
    sub = df[[x, y, z]].dropna()
    rxy = sub[x].corr(sub[y], method=method)
    rxz = sub[x].corr(sub[z], method=method)
    ryz = sub[y].corr(sub[z], method=method)
    denom = np.sqrt((1 - rxz ** 2) * (1 - ryz ** 2))
    partial = (rxy - rxz * ryz) / denom if denom else np.nan
    return pd.Series({
        "n": len(sub), "raw": rxy, "partial": partial,
        "shrinkage": 1 - abs(partial) / abs(rxy) if rxy else np.nan,
    })
