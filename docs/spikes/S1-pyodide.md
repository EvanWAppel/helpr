# S1: Python in the browser (Pyodide)

**Question:** Can the free tier teach pandas, Polars and DuckDB in the browser, and how big can the samples be?

**Date:** 2026-12-18. **Setup:** Pyodide 314.0.8 (Python 3.14.2) from the official console page, in Chromium on a 2019-class Intel MacBook Pro (8 threads, 16 GB). Data was synthetic and flights-shaped: carrier, origin, dep_delay, distance, day. The pane may have been backgrounded, so treat the timings as upper bounds.

## Package availability and first-load time (cold cache, incl. download)

| Package | Version | Load |
|---|---|---|
| pandas | 3.0.2 | 4.1 s |
| polars | 1.33.1 | 4.4 s |
| duckdb | 1.5.1 | 2.6 s |
| pyarrow | 22.0.0 | 4.1 s |
| pytest | 9.0.2 | 1.3 s |
| matplotlib | 3.10.8 | 2.7 s |

Pyodide core loads in about 1.5 s. Also in the distribution: numpy, scipy, scikit-learn, statsmodels, altair, narwhals, requests. Seaborn and plotly are not included.

## What works and what doesn't

| Operation | Result |
|---|---|
| pandas `read_csv`, `groupby`, `to_parquet`, `read_parquet` | ✅ Works, but **load pyarrow before importing pandas**. Importing it later broke parquet I/O for the whole session (`ArrowKeyError` on extension types). |
| DuckDB SQL on parquet/CSV files, on pandas DataFrames, `.df()`, `.pl()`, `COPY … TO parquet` | ✅ Works |
| Polars in memory: DataFrame from dict, `group_by`, lazy `filter/group_by/collect`, `to_pandas`, `from_pandas` | ✅ Works |
| Polars **file I/O**: `read_csv` (panics: can't spawn threads), `read_parquet`, `scan_parquet`, `write_parquet` (missing in this build) | ❌ Broken |
| pytest via `pytest.main([...])` | ✅ Works (0.6 s for a trivial file) |

## Timings (seconds)

| Rows | Parquet MB | CSV MB | pandas read_csv | pandas groupby | DuckDB groupby on parquet | DuckDB groupby on CSV |
|---|---|---|---|---|---|---|
| 100K | 0.6 | 1.9 | 0.04 | 0.02 | 0.11 | 2.3 |
| 500K | 3.0 | 9.6 | 0.21 | 0.10 | 0.25 | 3.8 |
| 1M | 6.1 | 19.2 | 0.41 | 0.16 | 0.38 | 5.8 |
| 2M | 12.1 | 38.4 | 0.77 | 0.31 | 0.68 | 9.7 |

Polars in memory on 1M rows: `group_by` 0.11 s, lazy pipeline 0.07 s.

## Verdict

1. **The free tier teaches all three libraries.** pandas and DuckDB work fully. Polars works in memory; get data into Polars through DuckDB (`duckdb.sql("from 'x.parquet'").pl()`) or `pl.from_pandas`. Polars file I/O is a paid-container lesson until Pyodide's build supports it. Re-test on each Pyodide upgrade.
2. **Ship samples as Parquet, never CSV.** DuckDB on CSV in WebAssembly is 10–15× slower than on Parquet.
3. **Sample ceiling:** about **2M rows / ~12 MB Parquet** per table stays sub-second for typical queries. Keep the default sample at 500K–1M rows. wasm32 caps memory at 4 GB per tab, so full datasets are paid-only (as the PRD already says).
4. **Startup budget:** about 1.5 s for core plus about 10 s for pandas+pyarrow+polars+duckdb on a cold cache. Preload Pyodide while the lesson renders, load packages per module (from `module.yaml`), and rely on browser caching for repeat visits.
5. **Load order:** the worker imports pyarrow before pandas (a regression test goes in V3).
