# EMSE public research materials

Materials for **Human–LLM Alignment and Class-Level Disagreement in Commit-Message Evaluation**.

This copy combines preserved numerical outputs, source identities, analysis code, and public exports of the held-out human ratings. It is separate from the original confidential peer-review supplement. Its primary public repository is [commit-message-evaluation-replication](https://github.com/05kimhr-cpu/commit-message-evaluation-replication). The repository and package are publicly accessible. The current publication status and file lineage are recorded in `provenance/public_package_manifest.json`; no release tag or new DOI is assigned in this archive.

The following annotation statement describes the public version:

The publicly released annotation files are derived from the original evaluation records. Only item identifiers and corresponding labels are retained in the public version. No annotation values were modified during this process.

## Start here

Read [QUICKSTART.md](QUICKSTART.md) for file verification and the supplied calculation command. Read [SCOPE_AND_RIGHTS.md](SCOPE_AND_RIGHTS.md) for distribution scope and licensing information.

## Contents

| Path | Contents |
| --- | --- |
| `data/human_labels/rater_A.csv` | Item IDs and recorded labels for 160 items from primary rater A. |
| `data/human_labels/rater_B.csv` | Item IDs and recorded labels for 160 items from primary rater B. |
| `data/human_labels/adjudicator.csv` | Item IDs and recorded correctness labels for 28 adjudications, rather than a third complete 160-item rating. |
| `data/predictions/` | Seven preserved numerical prediction files: six held-out files with 160 rows each and one development metric file with 120 rows. |
| `data/sources.jsonl` | Source identities, repository/commit links, dated access observations, and hashes of the preserved evaluation inputs for 160 held-out items. |
| `data/aggregate_confusion.json` | The manuscript's aggregate 3-by-3 human-consensus/primary-judge counts. |
| `data/aggregate_summary.json` | An unchanged historical numerical summary, including saved interval values. |
| `scripts/aggregate_reanalysis.py` | Existing standard-library code for selected primary-judge point estimates from aggregate counts. |
| `results/primary_point_estimates.json` | Preserved reference output of that calculation. |
| `historical_code/analyze.py` | Unchanged historical analysis code for inspection. Its instructions and workbook inputs do not define the current package entry point. |
| `provenance/annotation_export_manifest.json` | Record counts, columns, and source/export hashes for the three rating files. |
| `provenance/public_package_manifest.json` | Current preparation status, parent archive hashes, and current file mappings. |
| `provenance/historical/` | Two unchanged provenance JSON records from the earlier candidate packages. |
| `CHECKSUMS.sha256` | Current checksums for every other file in this package. |

## Rating fields

The CSV files use UTF-8 without a BOM and LF line endings. Original item identifiers, row order, column names, and retained label values are preserved.

- `item_id` links a held-out rating to the saved prediction and source records.
- `correctness(0/1/2)` records 0 = wrong, 1 = partial, and 2 = accurate. These are individual ratings, not newly calculated consensus labels.
- `direction(0/1/2/NA)` is retained for the two primary raters. Its literal `NA` values are preserved. Direction concerns additions and deletions, is excluded from the manuscript's main analysis, and has different applicability across raters.

Original workbooks, code diffs, candidate/developer-message text, free-text notes, workbook metadata, development-set human labels, and per-item derived consensus files are not included. Source paths and links identify inputs but do not contain their text.

## Calculation scope

The supplied command recalculates selected point estimates from the aggregate counts. It does not consume the newly included rating CSV files. The ratings and saved predictions also support item-level inspection, but an updated end-to-end workflow for all participant-level analyses is not supplied.

Model inference, confidence intervals, baseline correlations, paired comparisons, subgroup/repository-cluster analyses, and development diagnostics are not reproduced by that command. The package does not contain model checkpoints or complete original textual inputs. `historical_code/analyze.py` still expects the original XLSX workbooks and third-party Python packages; it was not adapted to the public CSV exports. No inference, statistical recalculation, or new annotation was performed when assembling this copy.

## Preserved input and provenance limitations

- Eight historical Llama-based NLI outputs have mismatched inputs: H020, H034, H046, H047, H071, H106, H112, and H123. Their saved numerical values remain unchanged. Joining by item ID does not certify the original scorer's input. Corrected local revision inputs are not included.
- The source audit dated 2026-10-23 confirmed original web commit identities for 156 items. H013, H017, H046, and H049 remained unverified at that time. These dated observations have not been refreshed for this copy. Source links and hashes are not an automated reconstruction procedure.
- Reduced numerical projections are distinct from the original sealed outputs. The existing BM25 correction, metric/seal mismatch, and judge-script hash divergence remain documented in the historical provenance. No new correction or seal certification is made here.
- Historical protocol, environment, seal documents, figures, and other generation scripts were not added. Historical chronology records do not establish independently certified preregistration.

## Version lineage

The original confidential supplement and the separate public rating export remain unchanged. Numerical predictions, aggregate counts, recorded labels, supplied code, and saved result values are preserved. Only the aggregate-input JSON's status description is updated for this public copy; its other fields are unchanged.

The two JSON files in `provenance/historical/` retain their earlier status and distribution statements byte for byte. Those statements describe the earlier candidates, not the current package. Their old paths, table hashes, and seal claims remain historical references. Use `provenance/public_package_manifest.json` and `CHECKSUMS.sha256` for the current file set.

The [existing Zenodo DOI](https://doi.org/10.5281/zenodo.22858265) identifies the earlier v1.1.0 archive. The current public package uses the GitHub repository linked above.
