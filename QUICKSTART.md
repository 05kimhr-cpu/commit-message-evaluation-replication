# Verify the files and inspect the supplied calculation

Extract the ZIP and enter its top-level directory. If using a GitHub checkout containing these files, run the commands from the directory containing this README and `CHECKSUMS.sha256`.

## File integrity

On a system with `sha256sum`, run:

```sh
sha256sum -c CHECKSUMS.sha256
```

This checks file integrity only. It does not validate the annotations or establish experimental chronology.

## Existing aggregate calculation

The supplied entry point is:

```sh
python3 scripts/aggregate_reanalysis.py data/aggregate_confusion.json
```

Only the Python standard library is required. The command uses no GPU, network requests, model download, API key, rating CSV, or original code diff. It prints JSON to standard output without modifying the supplied files.

The following values are copied from the preserved reference output and the earlier quickstart; they were not recalculated while preparing this copy:

| Quantity | Recorded value, rounded as in the manuscript |
| --- | --- |
| Items | 160 |
| Kendall tau-b | 0.599 |
| Quadratic-weighted kappa | 0.648 |
| Exact agreement | 73.8% |
| Mean absolute error | 0.281 |
| Macro-F1 | 0.628 |

`results/primary_point_estimates.json` is a preserved full-precision reference, not an input to the calculation. The input is the nine counts in `data/aggregate_confusion.json`, with human-consensus rows, saved primary-judge columns, and labels ordered 0, 1, 2.

## Public rating exports

The three CSV files are in `data/human_labels/`. Their original column names are retained. A and B each contain 160 records; the adjudicator file contains 28. For example, inspect a file using a CSV reader:

```python
import csv

with open("data/human_labels/rater_A.csv", encoding="utf-8", newline="") as stream:
    rows = list(csv.DictReader(stream))
```

Join ratings and saved held-out predictions by `item_id`. Preserve the documented eight-item NLI input-mismatch qualification. The development metric file has a separate 120-item scope and has no public development human-label file in this package.

## Limits

The aggregate command does not use the individual ratings or independently validate their correctness. It does not reproduce inference, confidence intervals, baseline correlations, human–human agreement, paired comparisons, subgroup/repository-cluster analyses, or development diagnostics. Saved intervals in `data/aggregate_summary.json` are historical outputs, not outputs of this command.

`historical_code/analyze.py` is an unchanged historical record. It expects original XLSX workbooks, uses third-party packages, and contains old execution instructions. Do not use it as the current package entry point. No statistical command was executed during this packaging step; code inspection and file-integrity checks are recorded separately.
