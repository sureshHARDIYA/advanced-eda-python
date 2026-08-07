# advanced-eda-python

**The dataset that lies to you on purpose.** `seaops` is a deterministic,
defect-switchable data generator: seven real-world data-quality defects, each
behind a flag you can turn off. Flip one off, re-run your analysis, and watch
the number move — that difference *is* the cost of the defect.

It is the companion code for the book **_Trust No Column: Exploratory Data
Analysis for Data You Didn't Collect_**. You do not need the book to use it.

[![CI](https://github.com/sureshHARDIYA/advanced-eda-python/actions/workflows/ci.yml/badge.svg)](https://github.com/sureshHARDIYA/advanced-eda-python/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

---

## Quickstart (about five minutes, ending in a real finding)

```bash
git clone https://github.com/sureshHARDIYA/advanced-eda-python.git
cd advanced-eda-python
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -e .
```

Now the one thing this repo exists to show — a defect changing an answer:

```python
from seaops import generate

on  = generate()                              # sentinels ON  (the default)
off = generate(defects={"sentinels": False})  # sentinels OFF

def temp_mean(tables):
    r = tables["readings"]
    return r.loc[r["sensor"] == "temperature", "value"].mean()

print(f"mean sea temperature WITH sentinels:    {temp_mean(on):8.2f} °C")
print(f"mean sea temperature WITHOUT sentinels: {temp_mean(off):8.2f} °C")
```

The only difference between the two runs is that failed sensors report `-9999`
instead of a null. That single convention drags the reported mean sea
temperature from a plausible **+8.2 °C** to **−25.5 °C** — below freezing, and
physically impossible for liquid seawater — a number no one would ship, produced
by code no one would flag. **Trust no column.**

Run the whole thing as a script to see the four tables and their sizes:

```bash
python seaops/generate.py
#        sites:         6 rows, 5 cols
#         pens:        48 rows, 5 cols
#     readings:   469,675 rows, 8 cols
#  feed_events:    31,344 rows, 8 cols
```

## The defects (the flag table)

Every entry in `DEFECTS` is `True` by default. Pass `defects={...}` to
`generate()` to override any subset; unspecified flags keep their default.

| Flag             | Default | What it injects                                                        | Where in the book |
| ---------------- | :-----: | ---------------------------------------------------------------------- | ----------------- |
| `sentinels`      |  `True` | Failed sensors report `-9999` instead of null (concentrated at NO-NO). | Chapter 1         |
| `redelivery`     |  `True` | At-least-once delivery duplicates ~0.3% of readings.                   | Chapter 1         |
| `units_drift`    |  `True` | Feed recorded in grams until 2025-02-14, kilograms after.              | Chapter 1         |
| `late_arrival`   |  `True` | Tablets sync late; the most recent days are incomplete.                | Chapter 1         |
| `outage`         |  `True` | One site (NO-VE) loses 11 consecutive days.                            | Chapter 1         |
| `reused_pen_ids` |  `True` | `pen_id` reused after a refit; two sensors share one id.               | Chapter 1         |
| `dst_ambiguity`  |  `True` | Local wall-clock times recorded with no UTC offset.                    | Chapter 1         |

```python
from seaops import generate, DEFECTS

all_on    = generate()                                    # every defect on
all_off   = generate(defects={d: False for d in DEFECTS}) # a clean baseline
one_off    = generate(defects={"units_drift": False})     # study one defect
```

`generate()` is **deterministic**: the same `seed` (default `20260301`) produces
byte-identical tables, so every figure and listing in the book reproduces
exactly. Change the seed for a fresh draw of the same distributions.

## Toggle defects from the command line

Installing the package also installs `seaops-cli`, so you can watch a defect
move a metric without writing a line of Python:

```bash
seaops-cli summary                        # all defects on (the default)
seaops-cli summary --disable sentinels    # turn one off and compare
seaops-cli summary --all-off --enable outage   # study one defect in isolation
seaops-cli export data/raw --format parquet     # materialise the four tables
```

The headline contrast, straight from the terminal:

```text
$ seaops-cli summary
  sentinel readings (value == -9999):   0.354%
  mean temperature (all rows):          -25.54 °C     <- the mean lies
  median temperature (all rows):          8.05 °C     <- the median holds

$ seaops-cli summary --disable sentinels
  sentinel readings (value == -9999):   0.000%
  mean temperature (all rows):            8.20 °C
  median temperature (all rows):          8.07 °C
```

## A schema-aware verification gate (not just prose)

An LLM in an EDA loop should return **structured, validated findings**, not a
paragraph. `seaops.verify` defines that structure with Pydantic and ships a
deterministic, rule-based checker that fills it in with **no model call** — so it
runs in CI and doubles as the ground-truth test for any AI version you bolt on.

```python
from seaops import generate
from seaops.verify import verify_all

for name, report in verify_all(generate()).items():
    print(name, "->", [a.anomaly_type for a in report.anomalies])
# readings    -> ['sentinel_value', 'grain_collision']
# feed_events -> ['unit_drift']
```

`EDAVerificationReport` / `ColumnAnomaly` are plain Pydantic models — pass them
as the `response_model` of an LLM call to force the model into the same validated
shape, then diff its answer against the rule-based one. Needs `pip install -e ".[ai]"`.

## Zero-copy intake with DuckDB

Don't load millions of rows into pandas just to compute per-segment rates.
`examples/duckdb_intake.py` scans Parquet directly and materialises only the
bounded summary:

```bash
pip install -e ".[duckdb]"
python examples/duckdb_intake.py     # finds NO-NO as the sentinel hot-spot
```

## Tests

```bash
pip install -e ".[all]" && pytest
```

The suite is the book's data contracts as executable checks: determinism, the
sentinel-moves-the-mean finding, a clean baseline with zero anomalies, and the
gate catching every injected defect.

## What you get back

`generate()` returns a `dict[str, pandas.DataFrame]` with four tables:

| Table         | Grain                              | Notable columns                                             |
| ------------- | ---------------------------------- | ----------------------------------------------------------- |
| `sites`       | one row per farm site              | `site_id`, `region`, `tz`, `commissioned_at`, `is_new`      |
| `pens`        | one row per pen                    | `pen_id`, `site_id`, `refitted`                             |
| `readings`    | one row per sensor reading (6-hourly) | `sensor`, `sensor_serial`, `ts_utc`, `value`, `quality_flag`, `ingested_at` |
| `feed_events` | one row per pen per day            | `qty`, `unit`, `qty_kg`, `automated_feeding`, `ingested_at` |

Sensors span `temperature`, `oxygen`, and `salinity` across six Norwegian
sites, June 2024 – March 2026.

## Regenerating the book's figures (optional)

```bash
pip install -e ".[figures]"
python figures/make_figures.py     # every figure in the book
python figures/make_cover.py       # the cover artwork
```

## Resolved environment

The pinned versions in `requirements.txt` are the exact ones the book was built
with — install those for byte-for-byte reproducibility:

| Package    | Version  |
| ---------- | -------- |
| Python     | 3.14.6   |
| pandas     | 3.0.5    |
| numpy      | 2.5.1    |
| matplotlib | 3.11.1   |

`pip install -e .` installs the looser ranges from `pyproject.toml` (pandas ≥ 3,
numpy ≥ 2), which is fine for exploration; use `pip install -r requirements.txt`
when you need the book's exact numbers.

## The book

**_Trust No Column_** teaches exploratory data analysis for data you did not
collect — the sentinel values, silent unit drifts, reused identifiers, and
timezone traps that corrupt an answer before you notice. This repository is the
dataset it runs on. Book repo: <https://github.com/sureshHARDIYA/Advanced-EDA---Book>.

## License

MIT — see [LICENSE](LICENSE). Use it in courses, workshops, and your own writing.
An attribution link back to the book is appreciated, not required.
