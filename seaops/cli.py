"""seaops-cli — toggle individual data defects and watch the metrics move.

The whole point of the book is that a single defect can change an answer. This
CLI makes that observable from a terminal: turn one defect off, regenerate, and
compare the summary.

    seaops-cli summary                          # all defects on (the default)
    seaops-cli summary --disable sentinels      # turn one defect off
    seaops-cli summary --all-off --enable outage  # study one defect in isolation
    seaops-cli export data/raw --format parquet # materialise the tables

Every flag name matches a key in `seaops.generate.DEFECTS`.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from seaops.generate import DEFECTS, SEED, generate


def _resolve_flags(args: argparse.Namespace) -> dict[str, bool]:
    """Turn --all-off / --enable / --disable into a concrete defect map."""
    base = {d: (not args.all_off) for d in DEFECTS}
    for d in args.enable or []:
        base[d] = True
    for d in args.disable or []:
        base[d] = False
    return base


def _build_tables(args: argparse.Namespace) -> dict:
    return generate(seed=args.seed, defects=_resolve_flags(args))


def _sentinel_pct(readings) -> float:
    if len(readings) == 0:
        return 0.0
    return float((readings["value"] == -9999.0).mean() * 100.0)


def cmd_summary(args: argparse.Namespace) -> int:
    flags = _resolve_flags(args)
    tables = generate(seed=args.seed, defects=flags)
    on = [d for d, v in flags.items() if v]

    print(f"seed={args.seed}   defects on: {', '.join(on) if on else '(none)'}")
    print("-" * 60)
    for name, df in tables.items():
        print(f"{name:>12}: {len(df):>10,} rows  {df.shape[1]} cols")

    r = tables["readings"]
    temp = r.loc[r["sensor"] == "temperature", "value"]
    print("-" * 60)
    print(f"  sentinel readings (value == -9999): {_sentinel_pct(r):6.3f}%")
    if len(temp):
        print(f"  mean temperature (all rows):        {temp.mean():8.2f} °C")
        print(f"  median temperature (all rows):      {temp.median():8.2f} °C")
    units = tables["feed_events"]["unit"].unique().tolist()
    print(f"  feed units present:                 {units}")
    return 0


def cmd_export(args: argparse.Namespace) -> int:
    tables = _build_tables(args)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    for name, df in tables.items():
        target = out / f"{name}.{args.format}"
        if args.format == "parquet":
            df.to_parquet(target, index=False)
        else:
            df.to_csv(target, index=False)
        print(f"  wrote {target}  ({len(df):,} rows)")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="seaops-cli",
        description="Toggle seaops data defects and observe the effect.",
    )
    parser.add_argument(
        "--version", action="version",
        version=f"seaops-cli (defects: {', '.join(DEFECTS)})",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    def add_common(p: argparse.ArgumentParser) -> None:
        p.add_argument("--seed", type=int, default=SEED,
                       help=f"RNG seed (default {SEED}; same seed = same data)")
        p.add_argument("--all-off", action="store_true",
                       help="start from a clean baseline (every defect off)")
        p.add_argument("--enable", action="append", choices=list(DEFECTS),
                       metavar="DEFECT", help="force a defect on (repeatable)")
        p.add_argument("--disable", action="append", choices=list(DEFECTS),
                       metavar="DEFECT", help="force a defect off (repeatable)")

    p_summary = sub.add_parser("summary", help="print table sizes + key metrics")
    add_common(p_summary)
    p_summary.set_defaults(func=cmd_summary)

    p_export = sub.add_parser("export", help="write the tables to disk")
    add_common(p_export)
    p_export.add_argument("out", help="output directory")
    p_export.add_argument("--format", choices=["parquet", "csv"],
                          default="parquet", help="output format (default parquet)")
    p_export.set_defaults(func=cmd_export)

    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
