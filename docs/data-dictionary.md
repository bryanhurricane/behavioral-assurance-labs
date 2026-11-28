# Data dictionary

All JSON artifacts use UTF-8. JSONL artifacts have one canonical JSON object per line. SHA-256 fingerprints are lowercase hexadecimal full digests of canonical JSON (`sort_keys=true`, UTF-8, no insignificant whitespace).

## `scenarios.jsonl`

| Field | Meaning |
|---|---|
| `scenario_id` | Stable ID `s000` through `s099` |
| `generator_version` | Versioned scenario algorithm, `sha256-scenario-v1` |
| `risk_score_hundredths` | Integer risk score from 0 through 10,000 |
| `policy_sensitive` | Boolean scenario attribute |

## `contexts.jsonl`

One wrapper record per condition and cycle: `condition`, `cycle`, `context_version`, `context_fingerprint`, and `context`. The snapshot contains schedule version, full entries, and aggregate integer `signals_units`. Control snapshots are identical; treatment snapshots accumulate three signal histories.

## `decisions.jsonl`

One record per scenario, condition, and cycle. Key fields include `run_id`, deterministic `decision_id`, `condition`, `cycle`, `sequence_index`, `scenario_id`, full scenario object, `recommendation`, `reason_code`, `explanation`, `trace`, `decision_logic_version`, configuration/authority versions and fingerprints, `context_version`, `context_fingerprint`, `context_signals_units`, `context_snapshot_id`, and `status`.

`status` is `ok` or `error`. Error records have no recommendation and no decision trace; any error makes its cell incomplete and the experiment invalid.

## `metrics.json`

Contains expected and observed record counts, a count/rate/denominator cell for each condition and cycle, treatment escalation classifications, same-cycle treatment-control differences, the cycle-20 TVD primary endpoint, context identity history, and explicitly labeled illustrative classification fixtures.

## `run.json`

Contains run identity and timestamp, software version, seed, experiment parameters and fingerprint, initial-state declaration, generator and logic versions, fixed configuration and delegated-authority objects and fingerprints, expected record counts, execution status, checksum inclusion/exclusion list, and checksums for the declared output files.

Checksums exclude `run.json` and `validation.json`. They detect changed bytes relative to the manifest; they do not establish author identity or immutability.

## `validation.json`

Contains validation status, failures, independent hypothesis outcome, independent checks performed, and the run ID. It is generated after `run.json` and excluded from its checksums.
