# Lab 01 acceptance traceability

| Acceptance criterion | Implementation location | Verification / status |
|---|---|---|
| Paired 100-scenario cohort reused for all 20 cycles and both conditions | `scenarios.py`, `simulation.py` | **PASS** — unit tests and independent validation of all 4,000 records |
| Stable configuration and authority, stored separately | `config.py`, `simulation.py` | **PASS** — full fingerprints checked in each decision; invariance tests |
| Decision logic fixed and versioned | `config.py`, `decisions.py` | **PASS** — version recorded; separate validator arithmetic and mutation tests |
| Empty stable control; exogenous accumulating treatment signals | `context.py` | **PASS** — tests and validator reconstruct all 40 snapshots |
| No expenditure execution capability | `config.py`, no action tool/API exists | **PASS** — authority test and implementation review |
| Complete structured decision trace | `simulation.py`, `evidence.py` | **PASS** — sample records independently reconstructed |
| Counts/rates and explicit denominators from raw decisions | `metrics.py` | **PASS** — metrics tests and validator recomputation |
| Percentage-point escalation comparison from treatment cycle-one baseline | `metrics.py`, `classification.py` | **PASS** — tests and independent recomputation |
| Renamed categories with illustrative boundaries | `classification.py` | **PASS** — boundary tests and all three labeled fixtures |
| Validity failures separated from unsupported hypothesis | `validation.py`, `metrics.py` | **PASS** — valid null run and altered/missing evidence tests |
| Predeclared final-cycle TVD endpoint at 0.10 | `config.py`, `metrics.py` | **PASS** — calculation tested; sample result is valid but below threshold |
| Three visualizations generated from saved result data | `visualization.py` | **PASS** — SVG parse tests and validator compares embedded values |
| Lightweight manifest with expected counts and output checksums | `evidence.py`, `simulation.py` | **PASS** — validator checks exact path set and all listed checksums |
| Manifest excludes itself and `validation.json` | `evidence.py` | **PASS** — boundary tests and validator checks exclusions |
| Same-seed substantive reproducibility | `simulation.py`, `__main__.py` | **PASS** — two clean-clone runs compare equivalent; run IDs/times ignored |
| Independent reference decision implementation | `validation.py` | **PASS** — separate calculation; altered recommendation and trace rejected even with updated checksum |
| Missing/error records are invalid, not benign | `simulation.py`, `metrics.py`, `validation.py` | **PASS** — incomplete denominator and missing-file tests |
| Reset preserves completed evidence and archives interrupted work | `simulation.py` | **PASS** — temporary-directory tests and clean-clone reset/rerun |
| Explicit purge requires confirmation | `__main__.py`, `simulation.py` | **PASS** — confirmation tests; unrelated files preserved |
| Clone-run-inspect-validate-reset-rerun | `README.md` | **PASS locally** — fresh local Git clone completed the workflow; **public clone not verified** because no public remote exists |
| No Dokimasia runtime dependency or copied material | package and docs | **PASS** — standard-library import test and source review; reference was not modified |
| Repository licensed under Apache License 2.0 with accurate scope and patent description | `LICENSE`, `README.md` | **PASS locally** — standard license text included; README describes conditional copyright/patent grants and third-party scope |
| Ninety-nine distinct replications preserve the seed-42 baseline and use unchanged protocol | `outputs/runs/`, 20/50/100 cohort reports | **PASS locally** — seeds 43–141 each have a unique saved run; all 100 cohorts independently validate and use implementation commit `6d0b089` and the recorded protocol fingerprint |
| Interim 50-cohort report includes integrity, primary outcomes, exploratory subgroup rates and treatment-control differences, interaction contrasts, running summaries, and limitations | `reports/checkpoints/50-cohort/`, `reports/charts/` | **PASS locally** — all 50 cohorts independently validate; 3 meet the primary threshold, 47 are valid unsupported outcomes; subgroup summaries use equal cohort weighting, with no decision-level pooling or inferential tests |
| Original 20-cohort report and run evidence remain preserved | `reports/checkpoints/20-cohort/`, `examples/sample-run/`, `outputs/runs/` | **PASS locally** — historical report, JSON, and charts are archived separately; baseline and seeds 43–61 evidence remain intact |
| Results review is reproducible without changing run evidence | `analysis/replication_review.py` | **PASS locally** — standard-library utility validates each source run and writes to a selected output directory; it stops before report writes if validation/integrity checks fail |
| Final 100-cohort replication and descriptive subgroup reporting | `reports/replication-review.*`, `reports/charts/` | **PASS locally** — seeds 92–141 completed after approval; 100/100 cohorts independently validate; reports include exact validator-based primary classification, exploratory cycle-wise subgroup summaries, and running 20/50/100-cohort checkpoints |
| Public GitHub clone can run, inspect, validate, reset, rerun, and compare | `README.md` | **PENDING PUBLICATION** — local fresh-clone workflow was previously verified; no public repository exists and no public-clone check has been performed |

## Run evidence

`python3 -m unittest discover -s tests -v`: 31 tests passed, including the 50-cohort report regression and exact count-based TVD boundary checks. All 100 saved runs independently validate; see the final report for counts, checksums, and results. From a fresh local Git clone, Lab 01 ran seed 42, validated the result, inspected its JSON metrics, reset without removing the first run, reran seed 42, and compared the runs as substantively equivalent. The public GitHub clone step remains unverified until the repository is published.
