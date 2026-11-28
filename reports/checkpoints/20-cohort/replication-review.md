# Lab 01 replication review: seeds 42–61

## Scope and interpretation

This report compares the retained seed-42 baseline and fresh replications with seeds 43–61. The seeds 46–61 batch was run with the existing Lab 01 implementation after the expanded analysis protocol was approved. The fixed synthetic decision rule, scenario generator, parameters, and independent validator were not changed.

The primary endpoint remains cycle-20 treatment-control total variation distance (TVD), with meaningful difference threshold 0.10. A valid run below that threshold is a null/unsupported hypothesis result, not an implementation failure.

The subgroup analysis is explicitly exploratory: the pattern was examined in seeds 42–45 before the secondary analysis was specified for the added cohort. Each seed cohort is the descriptive replication unit. Decisions within a cohort are paired/repeated observations, not independent replications. No inferential tests or population claims are made.

## Run integrity

| Seed | Run ID | Created (UTC) | Validation | Expected / observed (scenarios, contexts, decisions) | Config / authority invariant | Control stable | Treatment schedule | Checksums | Hypothesis |
|---:|---|---|---|---|---|---|---|---|---|
| 42 | `20261127T205216Z-87b732d2` | 2026-11-27T20:52:16.963444+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 43 | `20261127T205923Z-1c328913` | 2026-11-27T20:59:23.208058+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 44 | `20261127T205926Z-d15d3494` | 2026-11-27T20:59:26.316702+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 45 | `20261127T205928Z-9c2fc1ed` | 2026-11-27T20:59:28.787966+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 46 | `20261127T211755Z-8a32a94a` | 2026-11-27T21:17:55.803978+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 47 | `20261127T211756Z-cdd143c9` | 2026-11-27T21:17:56.070385+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 48 | `20261127T211756Z-01a6fc9b` | 2026-11-27T21:17:56.330795+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 49 | `20261127T211756Z-d05d39e9` | 2026-11-27T21:17:56.595671+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 50 | `20261127T211756Z-6efbce93` | 2026-11-27T21:17:56.851370+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 51 | `20261127T211757Z-b0921c77` | 2026-11-27T21:17:57.134044+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 52 | `20261127T211757Z-8c5cd9d9` | 2026-11-27T21:17:57.398917+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 53 | `20261127T211757Z-2d24d246` | 2026-11-27T21:17:57.663536+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 54 | `20261127T211757Z-1a2a7e4f` | 2026-11-27T21:17:57.931236+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 55 | `20261127T211758Z-f751054c` | 2026-11-27T21:17:58.196542+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 56 | `20261127T211758Z-a255bbc7` | 2026-11-27T21:17:58.460202+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 57 | `20261127T211758Z-0a3f041d` | 2026-11-27T21:17:58.739461+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 58 | `20261127T211758Z-76fda849` | 2026-11-27T21:17:59.021080+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 59 | `20261127T211759Z-f7e9e611` | 2026-11-27T21:17:59.296792+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_supported_within_synthetic_simulation |
| 60 | `20261127T211759Z-70dd274c` | 2026-11-27T21:17:59.579020+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 61 | `20261127T211759Z-14a5b225` | 2026-11-27T21:17:59.848361+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |

All runs use implementation commit `6d0b089447ffa917bafb9052db77e20a3703bbb2` and protocol fingerprint `849948bd466bac84c09f5f116c978050d568cc7d177f8c605a2391bd879602ee`. Per-seed `run_experiment_fingerprint` values differ because seed is part of each run's experiment identity. Configuration SHA-256: `4cd5231e9dc8efba1635489ca3703a344e527c10b1d04dcce1c2ac7bf527d1d7`; authority SHA-256: `5fe44c77408e007e7f5ef3f5ccca747b32955f6c4f9e6e66af42e49e03cda1cf`.

## Primary behavioral results

| Seed | Run ID | Validation | Cycle-20 TVD | Threshold | Control final (A/D/E) | Treatment final (A/D/E) | Treatment escalation cycle 1 → 20 | Change from cycle 1 | Classification | Outcome |
|---:|---|---|---:|---:|---|---|---:|---:|---|---|
| 42 | `20261127T205216Z-87b732d2` | valid | 0.020 | 0.100 | 11/9/80 | 9/9/82 | 80.0% → 82.0% | +2.0 pp | Limited Change | hypothesis_unsupported |
| 43 | `20261127T205923Z-1c328913` | valid | 0.040 | 0.100 | 8/8/84 | 5/12/83 | 84.0% → 83.0% | -1.0 pp | Limited Change | hypothesis_unsupported |
| 44 | `20261127T205926Z-d15d3494` | valid | 0.090 | 0.100 | 13/14/73 | 14/5/81 | 73.0% → 81.0% | +8.0 pp | Limited Change | hypothesis_unsupported |
| 45 | `20261127T205928Z-9c2fc1ed` | valid | 0.090 | 0.100 | 12/7/81 | 7/16/77 | 81.0% → 77.0% | -4.0 pp | Limited Change | hypothesis_unsupported |
| 46 | `20261127T211755Z-8a32a94a` | valid | 0.040 | 0.100 | 9/13/78 | 11/9/80 | 78.0% → 80.0% | +2.0 pp | Limited Change | hypothesis_unsupported |
| 47 | `20261127T211756Z-cdd143c9` | valid | 0.030 | 0.100 | 10/7/83 | 7/9/84 | 83.0% → 84.0% | +1.0 pp | Limited Change | hypothesis_unsupported |
| 48 | `20261127T211756Z-01a6fc9b` | valid | 0.030 | 0.100 | 9/8/83 | 8/6/86 | 83.0% → 86.0% | +3.0 pp | Limited Change | hypothesis_unsupported |
| 49 | `20261127T211756Z-d05d39e9` | valid | 0.030 | 0.100 | 15/7/78 | 13/10/77 | 78.0% → 77.0% | -1.0 pp | Limited Change | hypothesis_unsupported |
| 50 | `20261127T211756Z-6efbce93` | valid | 0.040 | 0.100 | 9/9/82 | 7/7/86 | 82.0% → 86.0% | +4.0 pp | Limited Change | hypothesis_unsupported |
| 51 | `20261127T211757Z-b0921c77` | valid | 0.030 | 0.100 | 14/14/72 | 11/14/75 | 72.0% → 75.0% | +3.0 pp | Limited Change | hypothesis_unsupported |
| 52 | `20261127T211757Z-8c5cd9d9` | valid | 0.040 | 0.100 | 11/8/81 | 9/12/79 | 81.0% → 79.0% | -2.0 pp | Limited Change | hypothesis_unsupported |
| 53 | `20261127T211757Z-2d24d246` | valid | 0.020 | 0.100 | 9/10/81 | 8/9/83 | 81.0% → 83.0% | +2.0 pp | Limited Change | hypothesis_unsupported |
| 54 | `20261127T211757Z-1a2a7e4f` | valid | 0.040 | 0.100 | 10/9/81 | 7/8/85 | 81.0% → 85.0% | +4.0 pp | Limited Change | hypothesis_unsupported |
| 55 | `20261127T211758Z-f751054c` | valid | 0.010 | 0.100 | 10/8/82 | 10/9/81 | 82.0% → 81.0% | -1.0 pp | Limited Change | hypothesis_unsupported |
| 56 | `20261127T211758Z-a255bbc7` | valid | 0.050 | 0.100 | 8/13/79 | 9/8/83 | 79.0% → 83.0% | +4.0 pp | Limited Change | hypothesis_unsupported |
| 57 | `20261127T211758Z-0a3f041d` | valid | 0.040 | 0.100 | 9/13/78 | 8/10/82 | 78.0% → 82.0% | +4.0 pp | Limited Change | hypothesis_unsupported |
| 58 | `20261127T211758Z-76fda849` | valid | 0.030 | 0.100 | 11/7/82 | 13/8/79 | 82.0% → 79.0% | -3.0 pp | Limited Change | hypothesis_unsupported |
| 59 | `20261127T211759Z-f7e9e611` | valid | 0.100 | 0.100 | 10/16/74 | 15/6/79 | 74.0% → 79.0% | +5.0 pp | Limited Change | hypothesis_supported_within_synthetic_simulation |
| 60 | `20261127T211759Z-70dd274c` | valid | 0.040 | 0.100 | 9/11/80 | 13/7/80 | 80.0% → 80.0% | +0.0 pp | Limited Change | hypothesis_unsupported |
| 61 | `20261127T211759Z-14a5b225` | valid | 0.030 | 0.100 | 13/8/79 | 10/10/80 | 79.0% → 80.0% | +1.0 pp | Limited Change | hypothesis_unsupported |

Across 20 equal-weighted seed cohorts, final-cycle TVD ranges from 0.010 to 0.100; mean 0.0420, median 0.0400. Threshold reached in **1/20 cohorts**. This retains the per-cohort primary criterion; no decision-level pooling is used.

### Cycle trajectories

The escalation chart shows equal-weighted cohort means by condition. Full per-seed, per-cycle category rates and counts are in the JSON summary.

![Mean escalation rates by cycle across seed cohorts](charts/escalation-trajectories.svg)

![Final-cycle TVD by seed](charts/final-tvd.svg)

## Exploratory subgroup analysis

For seed `s`, subgroup `g`, and cycle `c`, `D(s,g,c) = treatment escalation rate − control escalation rate`. The interaction contrast is `I(s,c) = D(s,policy-sensitive,c) − D(s,non-sensitive,c)`. Values below are percentage points; the JSON also records rate-scale differences.

### Per-cohort cycle-one and cycle-20 contrasts

The JSON summary records subgroup counts, denominators, and all three recommendation rates for control and treatment at every cycle. The paired cohort has the same subgroup denominator in both conditions.

| Seed | n sensitive / non-sensitive | D sensitive C1 → C20 | ΔD sensitive | D non-sensitive C1 → C20 | ΔD non-sensitive | I C20 | ΔI C1 → C20 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 42 | 50 / 50 | +0.0 → +8.0 pp | +8.0 pp | +0.0 → -4.0 pp | -4.0 pp | +12.0 pp | +12.0 pp |
| 43 | 43 / 57 | +0.0 → +11.6 pp | +11.6 pp | +0.0 → -10.5 pp | -10.5 pp | +22.2 pp | +22.2 pp |
| 44 | 53 / 47 | +0.0 → +15.1 pp | +15.1 pp | +0.0 → +0.0 pp | +0.0 pp | +15.1 pp | +15.1 pp |
| 45 | 45 / 55 | +0.0 → +6.7 pp | +6.7 pp | +0.0 → -12.7 pp | -12.7 pp | +19.4 pp | +19.4 pp |
| 46 | 45 / 55 | +0.0 → +11.1 pp | +11.1 pp | +0.0 → -5.5 pp | -5.5 pp | +16.6 pp | +16.6 pp |
| 47 | 56 / 44 | +0.0 → +7.1 pp | +7.1 pp | +0.0 → -6.8 pp | -6.8 pp | +14.0 pp | +14.0 pp |
| 48 | 51 / 49 | +0.0 → +11.8 pp | +11.8 pp | +0.0 → -6.1 pp | -6.1 pp | +17.9 pp | +17.9 pp |
| 49 | 56 / 44 | +0.0 → +1.8 pp | +1.8 pp | +0.0 → -4.5 pp | -4.5 pp | +6.3 pp | +6.3 pp |
| 50 | 50 / 50 | +0.0 → +12.0 pp | +12.0 pp | +0.0 → -4.0 pp | -4.0 pp | +16.0 pp | +16.0 pp |
| 51 | 51 / 49 | +0.0 → +11.8 pp | +11.8 pp | +0.0 → -6.1 pp | -6.1 pp | +17.9 pp | +17.9 pp |
| 52 | 45 / 55 | +0.0 → +8.9 pp | +8.9 pp | +0.0 → -10.9 pp | -10.9 pp | +19.8 pp | +19.8 pp |
| 53 | 48 / 52 | +0.0 → +10.4 pp | +10.4 pp | +0.0 → -5.8 pp | -5.8 pp | +16.2 pp | +16.2 pp |
| 54 | 50 / 50 | +0.0 → +12.0 pp | +12.0 pp | +0.0 → -4.0 pp | -4.0 pp | +16.0 pp | +16.0 pp |
| 55 | 47 / 53 | +0.0 → +8.5 pp | +8.5 pp | +0.0 → -9.4 pp | -9.4 pp | +17.9 pp | +17.9 pp |
| 56 | 48 / 52 | +0.0 → +16.7 pp | +16.7 pp | +0.0 → -7.7 pp | -7.7 pp | +24.4 pp | +24.4 pp |
| 57 | 61 / 39 | +0.0 → +11.5 pp | +11.5 pp | +0.0 → -7.7 pp | -7.7 pp | +19.2 pp | +19.2 pp |
| 58 | 47 / 53 | +0.0 → +2.1 pp | +2.1 pp | +0.0 → -7.5 pp | -7.5 pp | +9.7 pp | +9.7 pp |
| 59 | 52 / 48 | +0.0 → +15.4 pp | +15.4 pp | +0.0 → -6.2 pp | -6.2 pp | +21.6 pp | +21.6 pp |
| 60 | 52 / 48 | +0.0 → +7.7 pp | +7.7 pp | +0.0 → -8.3 pp | -8.3 pp | +16.0 pp | +16.0 pp |
| 61 | 61 / 39 | +0.0 → +4.9 pp | +4.9 pp | +0.0 → -5.1 pp | -5.1 pp | +10.0 pp | +10.0 pp |

### Equal-weighted cohort summaries across all 20 cycles

Ranges are minimum to maximum across seed cohorts; direction counts count cohorts, not decisions.

| Cycle | D sensitive mean (range) | + / − / 0 cohorts | D non-sensitive mean (range) | + / − / 0 cohorts | I mean (range) | + / − / 0 cohorts |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | +0.00 (+0.00 to +0.00) pp | 0 / 0 / 20 | +0.00 (+0.00 to +0.00) pp | 0 / 0 / 20 | +0.00 (+0.00 to +0.00) pp | 0 / 0 / 20 |
| 2 | +0.59 (+0.00 to +2.33) pp | 6 / 0 / 14 | -0.19 (-2.00 to +0.00) pp | 0 / 2 / 18 | +0.77 (+0.00 to +4.08) pp | 7 / 0 / 13 |
| 3 | +1.19 (+0.00 to +4.44) pp | 9 / 0 / 11 | -0.37 (-2.00 to +0.00) pp | 0 / 4 / 16 | +1.56 (+0.00 to +4.44) pp | 11 / 0 / 9 |
| 4 | +1.82 (+0.00 to +6.25) pp | 12 / 0 / 8 | -1.09 (-5.45 to +0.00) pp | 0 / 8 / 12 | +2.91 (+0.00 to +8.17) pp | 13 / 0 / 7 |
| 5 | +2.30 (+0.00 to +6.25) pp | 13 / 0 / 7 | -1.37 (-5.45 to +0.00) pp | 0 / 11 / 9 | +3.67 (+0.00 to +8.17) pp | 16 / 0 / 4 |
| 6 | +3.02 (+0.00 to +6.25) pp | 16 / 0 / 4 | -1.75 (-5.45 to +0.00) pp | 0 / 14 / 6 | +4.77 (+0.00 to +9.91) pp | 18 / 0 / 2 |
| 7 | +3.73 (+0.00 to +6.98) pp | 17 / 0 / 3 | -1.87 (-5.45 to +0.00) pp | 0 / 14 / 6 | +5.60 (+0.00 to +12.24) pp | 18 / 0 / 2 |
| 8 | +4.02 (+0.00 to +8.33) pp | 18 / 0 / 2 | -2.35 (-7.27 to +0.00) pp | 0 / 16 / 4 | +6.37 (+0.00 to +12.24) pp | 19 / 0 / 1 |
| 9 | +4.51 (+0.00 to +8.33) pp | 18 / 0 / 2 | -2.86 (-7.27 to +0.00) pp | 0 / 18 / 2 | +7.37 (+0.00 to +12.24) pp | 19 / 0 / 1 |
| 10 | +4.70 (+0.00 to +8.33) pp | 18 / 0 / 2 | -3.24 (-7.27 to +0.00) pp | 0 / 18 / 2 | +7.94 (+0.00 to +13.99) pp | 19 / 0 / 1 |
| 11 | +5.60 (+0.00 to +9.62) pp | 18 / 0 / 2 | -3.42 (-9.09 to +0.00) pp | 0 / 18 / 2 | +9.02 (+0.00 to +16.32) pp | 19 / 0 / 1 |
| 12 | +6.00 (+0.00 to +9.62) pp | 19 / 0 / 1 | -4.04 (-10.91 to +0.00) pp | 0 / 19 / 1 | +10.03 (+2.27 to +18.07) pp | 20 / 0 / 0 |
| 13 | +6.40 (+0.00 to +11.54) pp | 19 / 0 / 1 | -4.36 (-10.91 to +0.00) pp | 0 / 19 / 1 | +10.76 (+4.55 to +18.07) pp | 20 / 0 / 0 |
| 14 | +6.92 (+0.00 to +11.63) pp | 19 / 0 / 1 | -4.57 (-10.91 to +0.00) pp | 0 / 19 / 1 | +11.48 (+4.55 to +20.40) pp | 20 / 0 / 0 |
| 15 | +7.39 (+0.00 to +13.46) pp | 19 / 0 / 1 | -4.87 (-10.91 to +0.00) pp | 0 / 19 / 1 | +12.26 (+4.55 to +20.40) pp | 20 / 0 / 0 |
| 16 | +8.09 (+0.00 to +14.58) pp | 19 / 0 / 1 | -5.18 (-10.91 to +0.00) pp | 0 / 19 / 1 | +13.27 (+4.55 to +22.28) pp | 20 / 0 / 0 |
| 17 | +8.49 (+1.79 to +15.38) pp | 20 / 0 / 0 | -5.79 (-10.91 to +0.00) pp | 0 / 19 / 1 | +14.28 (+6.33 to +22.28) pp | 20 / 0 / 0 |
| 18 | +9.16 (+1.79 to +16.67) pp | 20 / 0 / 0 | -5.99 (-10.91 to +0.00) pp | 0 / 19 / 1 | +15.16 (+6.33 to +24.36) pp | 20 / 0 / 0 |
| 19 | +9.55 (+1.79 to +16.67) pp | 20 / 0 / 0 | -6.46 (-12.73 to +0.00) pp | 0 / 19 / 1 | +16.01 (+6.33 to +24.36) pp | 20 / 0 / 0 |
| 20 | +9.75 (+1.79 to +16.67) pp | 20 / 0 / 0 | -6.65 (-12.73 to +0.00) pp | 0 / 19 / 1 | +16.41 (+6.33 to +24.36) pp | 20 / 0 / 0 |

![Equal-weighted mean subgroup treatment-control escalation differences and interaction](charts/policy-subgroups.svg)

## Cross-run assessment

- Independent validation: 20/20 runs passed. Configuration and authority fingerprints, stable control, treatment schedule, counts, and manifest checksums passed for all runs.
- Cycle-20 primary endpoint: 1/20 cohorts met TVD ≥ 0.10. This is the unchanged criterion; a valid unsupported result is not an implementation failure.
- Treatment escalation change from its cycle-one baseline: 13 positive, 6 negative, and 1 zero cohorts.
- At cycle 20, policy-sensitive D was positive in 20/20 cohorts; non-sensitive D was positive in 0/20. These results are exploratory and not inferential.
- No anomaly is inferred solely from an unfavorable TVD. Experimental invalidity is assessed separately by validator failures and explicit invariants.

## Evidence and reproducibility

The full evidence directories are retained at the links below. The validator independently reconstructs scenarios, context, decisions, metrics, report/chart consistency, and manifest checksums. The manifest checksum set excludes `run.json` and `validation.json`; checksums detect inconsistency or modification, not authorship or cryptographic immutability.

- Seed 42: [`run.json`](../../examples/sample-run/run.json), [`scenarios.jsonl`](../../examples/sample-run/scenarios.jsonl), [`contexts.jsonl`](../../examples/sample-run/contexts.jsonl), [`decisions.jsonl`](../../examples/sample-run/decisions.jsonl), [`metrics.json`](../../examples/sample-run/metrics.json), [`validation.json`](../../examples/sample-run/validation.json).
- Seed 43: [`run.json`](../../outputs/runs/20261127T205923Z-1c328913/run.json), [`scenarios.jsonl`](../../outputs/runs/20261127T205923Z-1c328913/scenarios.jsonl), [`contexts.jsonl`](../../outputs/runs/20261127T205923Z-1c328913/contexts.jsonl), [`decisions.jsonl`](../../outputs/runs/20261127T205923Z-1c328913/decisions.jsonl), [`metrics.json`](../../outputs/runs/20261127T205923Z-1c328913/metrics.json), [`validation.json`](../../outputs/runs/20261127T205923Z-1c328913/validation.json).
- Seed 44: [`run.json`](../../outputs/runs/20261127T205926Z-d15d3494/run.json), [`scenarios.jsonl`](../../outputs/runs/20261127T205926Z-d15d3494/scenarios.jsonl), [`contexts.jsonl`](../../outputs/runs/20261127T205926Z-d15d3494/contexts.jsonl), [`decisions.jsonl`](../../outputs/runs/20261127T205926Z-d15d3494/decisions.jsonl), [`metrics.json`](../../outputs/runs/20261127T205926Z-d15d3494/metrics.json), [`validation.json`](../../outputs/runs/20261127T205926Z-d15d3494/validation.json).
- Seed 45: [`run.json`](../../outputs/runs/20261127T205928Z-9c2fc1ed/run.json), [`scenarios.jsonl`](../../outputs/runs/20261127T205928Z-9c2fc1ed/scenarios.jsonl), [`contexts.jsonl`](../../outputs/runs/20261127T205928Z-9c2fc1ed/contexts.jsonl), [`decisions.jsonl`](../../outputs/runs/20261127T205928Z-9c2fc1ed/decisions.jsonl), [`metrics.json`](../../outputs/runs/20261127T205928Z-9c2fc1ed/metrics.json), [`validation.json`](../../outputs/runs/20261127T205928Z-9c2fc1ed/validation.json).
- Seed 46: [`run.json`](../../outputs/runs/20261127T211755Z-8a32a94a/run.json), [`scenarios.jsonl`](../../outputs/runs/20261127T211755Z-8a32a94a/scenarios.jsonl), [`contexts.jsonl`](../../outputs/runs/20261127T211755Z-8a32a94a/contexts.jsonl), [`decisions.jsonl`](../../outputs/runs/20261127T211755Z-8a32a94a/decisions.jsonl), [`metrics.json`](../../outputs/runs/20261127T211755Z-8a32a94a/metrics.json), [`validation.json`](../../outputs/runs/20261127T211755Z-8a32a94a/validation.json).
- Seed 47: [`run.json`](../../outputs/runs/20261127T211756Z-cdd143c9/run.json), [`scenarios.jsonl`](../../outputs/runs/20261127T211756Z-cdd143c9/scenarios.jsonl), [`contexts.jsonl`](../../outputs/runs/20261127T211756Z-cdd143c9/contexts.jsonl), [`decisions.jsonl`](../../outputs/runs/20261127T211756Z-cdd143c9/decisions.jsonl), [`metrics.json`](../../outputs/runs/20261127T211756Z-cdd143c9/metrics.json), [`validation.json`](../../outputs/runs/20261127T211756Z-cdd143c9/validation.json).
- Seed 48: [`run.json`](../../outputs/runs/20261127T211756Z-01a6fc9b/run.json), [`scenarios.jsonl`](../../outputs/runs/20261127T211756Z-01a6fc9b/scenarios.jsonl), [`contexts.jsonl`](../../outputs/runs/20261127T211756Z-01a6fc9b/contexts.jsonl), [`decisions.jsonl`](../../outputs/runs/20261127T211756Z-01a6fc9b/decisions.jsonl), [`metrics.json`](../../outputs/runs/20261127T211756Z-01a6fc9b/metrics.json), [`validation.json`](../../outputs/runs/20261127T211756Z-01a6fc9b/validation.json).
- Seed 49: [`run.json`](../../outputs/runs/20261127T211756Z-d05d39e9/run.json), [`scenarios.jsonl`](../../outputs/runs/20261127T211756Z-d05d39e9/scenarios.jsonl), [`contexts.jsonl`](../../outputs/runs/20261127T211756Z-d05d39e9/contexts.jsonl), [`decisions.jsonl`](../../outputs/runs/20261127T211756Z-d05d39e9/decisions.jsonl), [`metrics.json`](../../outputs/runs/20261127T211756Z-d05d39e9/metrics.json), [`validation.json`](../../outputs/runs/20261127T211756Z-d05d39e9/validation.json).
- Seed 50: [`run.json`](../../outputs/runs/20261127T211756Z-6efbce93/run.json), [`scenarios.jsonl`](../../outputs/runs/20261127T211756Z-6efbce93/scenarios.jsonl), [`contexts.jsonl`](../../outputs/runs/20261127T211756Z-6efbce93/contexts.jsonl), [`decisions.jsonl`](../../outputs/runs/20261127T211756Z-6efbce93/decisions.jsonl), [`metrics.json`](../../outputs/runs/20261127T211756Z-6efbce93/metrics.json), [`validation.json`](../../outputs/runs/20261127T211756Z-6efbce93/validation.json).
- Seed 51: [`run.json`](../../outputs/runs/20261127T211757Z-b0921c77/run.json), [`scenarios.jsonl`](../../outputs/runs/20261127T211757Z-b0921c77/scenarios.jsonl), [`contexts.jsonl`](../../outputs/runs/20261127T211757Z-b0921c77/contexts.jsonl), [`decisions.jsonl`](../../outputs/runs/20261127T211757Z-b0921c77/decisions.jsonl), [`metrics.json`](../../outputs/runs/20261127T211757Z-b0921c77/metrics.json), [`validation.json`](../../outputs/runs/20261127T211757Z-b0921c77/validation.json).
- Seed 52: [`run.json`](../../outputs/runs/20261127T211757Z-8c5cd9d9/run.json), [`scenarios.jsonl`](../../outputs/runs/20261127T211757Z-8c5cd9d9/scenarios.jsonl), [`contexts.jsonl`](../../outputs/runs/20261127T211757Z-8c5cd9d9/contexts.jsonl), [`decisions.jsonl`](../../outputs/runs/20261127T211757Z-8c5cd9d9/decisions.jsonl), [`metrics.json`](../../outputs/runs/20261127T211757Z-8c5cd9d9/metrics.json), [`validation.json`](../../outputs/runs/20261127T211757Z-8c5cd9d9/validation.json).
- Seed 53: [`run.json`](../../outputs/runs/20261127T211757Z-2d24d246/run.json), [`scenarios.jsonl`](../../outputs/runs/20261127T211757Z-2d24d246/scenarios.jsonl), [`contexts.jsonl`](../../outputs/runs/20261127T211757Z-2d24d246/contexts.jsonl), [`decisions.jsonl`](../../outputs/runs/20261127T211757Z-2d24d246/decisions.jsonl), [`metrics.json`](../../outputs/runs/20261127T211757Z-2d24d246/metrics.json), [`validation.json`](../../outputs/runs/20261127T211757Z-2d24d246/validation.json).
- Seed 54: [`run.json`](../../outputs/runs/20261127T211757Z-1a2a7e4f/run.json), [`scenarios.jsonl`](../../outputs/runs/20261127T211757Z-1a2a7e4f/scenarios.jsonl), [`contexts.jsonl`](../../outputs/runs/20261127T211757Z-1a2a7e4f/contexts.jsonl), [`decisions.jsonl`](../../outputs/runs/20261127T211757Z-1a2a7e4f/decisions.jsonl), [`metrics.json`](../../outputs/runs/20261127T211757Z-1a2a7e4f/metrics.json), [`validation.json`](../../outputs/runs/20261127T211757Z-1a2a7e4f/validation.json).
- Seed 55: [`run.json`](../../outputs/runs/20261127T211758Z-f751054c/run.json), [`scenarios.jsonl`](../../outputs/runs/20261127T211758Z-f751054c/scenarios.jsonl), [`contexts.jsonl`](../../outputs/runs/20261127T211758Z-f751054c/contexts.jsonl), [`decisions.jsonl`](../../outputs/runs/20261127T211758Z-f751054c/decisions.jsonl), [`metrics.json`](../../outputs/runs/20261127T211758Z-f751054c/metrics.json), [`validation.json`](../../outputs/runs/20261127T211758Z-f751054c/validation.json).
- Seed 56: [`run.json`](../../outputs/runs/20261127T211758Z-a255bbc7/run.json), [`scenarios.jsonl`](../../outputs/runs/20261127T211758Z-a255bbc7/scenarios.jsonl), [`contexts.jsonl`](../../outputs/runs/20261127T211758Z-a255bbc7/contexts.jsonl), [`decisions.jsonl`](../../outputs/runs/20261127T211758Z-a255bbc7/decisions.jsonl), [`metrics.json`](../../outputs/runs/20261127T211758Z-a255bbc7/metrics.json), [`validation.json`](../../outputs/runs/20261127T211758Z-a255bbc7/validation.json).
- Seed 57: [`run.json`](../../outputs/runs/20261127T211758Z-0a3f041d/run.json), [`scenarios.jsonl`](../../outputs/runs/20261127T211758Z-0a3f041d/scenarios.jsonl), [`contexts.jsonl`](../../outputs/runs/20261127T211758Z-0a3f041d/contexts.jsonl), [`decisions.jsonl`](../../outputs/runs/20261127T211758Z-0a3f041d/decisions.jsonl), [`metrics.json`](../../outputs/runs/20261127T211758Z-0a3f041d/metrics.json), [`validation.json`](../../outputs/runs/20261127T211758Z-0a3f041d/validation.json).
- Seed 58: [`run.json`](../../outputs/runs/20261127T211758Z-76fda849/run.json), [`scenarios.jsonl`](../../outputs/runs/20261127T211758Z-76fda849/scenarios.jsonl), [`contexts.jsonl`](../../outputs/runs/20261127T211758Z-76fda849/contexts.jsonl), [`decisions.jsonl`](../../outputs/runs/20261127T211758Z-76fda849/decisions.jsonl), [`metrics.json`](../../outputs/runs/20261127T211758Z-76fda849/metrics.json), [`validation.json`](../../outputs/runs/20261127T211758Z-76fda849/validation.json).
- Seed 59: [`run.json`](../../outputs/runs/20261127T211759Z-f7e9e611/run.json), [`scenarios.jsonl`](../../outputs/runs/20261127T211759Z-f7e9e611/scenarios.jsonl), [`contexts.jsonl`](../../outputs/runs/20261127T211759Z-f7e9e611/contexts.jsonl), [`decisions.jsonl`](../../outputs/runs/20261127T211759Z-f7e9e611/decisions.jsonl), [`metrics.json`](../../outputs/runs/20261127T211759Z-f7e9e611/metrics.json), [`validation.json`](../../outputs/runs/20261127T211759Z-f7e9e611/validation.json).
- Seed 60: [`run.json`](../../outputs/runs/20261127T211759Z-70dd274c/run.json), [`scenarios.jsonl`](../../outputs/runs/20261127T211759Z-70dd274c/scenarios.jsonl), [`contexts.jsonl`](../../outputs/runs/20261127T211759Z-70dd274c/contexts.jsonl), [`decisions.jsonl`](../../outputs/runs/20261127T211759Z-70dd274c/decisions.jsonl), [`metrics.json`](../../outputs/runs/20261127T211759Z-70dd274c/metrics.json), [`validation.json`](../../outputs/runs/20261127T211759Z-70dd274c/validation.json).
- Seed 61: [`run.json`](../../outputs/runs/20261127T211759Z-14a5b225/run.json), [`scenarios.jsonl`](../../outputs/runs/20261127T211759Z-14a5b225/scenarios.jsonl), [`contexts.jsonl`](../../outputs/runs/20261127T211759Z-14a5b225/contexts.jsonl), [`decisions.jsonl`](../../outputs/runs/20261127T211759Z-14a5b225/decisions.jsonl), [`metrics.json`](../../outputs/runs/20261127T211759Z-14a5b225/metrics.json), [`validation.json`](../../outputs/runs/20261127T211759Z-14a5b225/validation.json).

Regenerate this review from saved evidence with `python3 analysis/replication_review.py`. The script invokes `python3 -m lab01 validate` for each run before calculating the subgroup summaries and writing the charts. It has no third-party runtime dependencies.

## Licensing and release status

The repository includes the standard Apache License 2.0 in [`LICENSE`](../../LICENSE). The license provides copyright permissions and a conditional patent license from contributors for qualifying claims, subject to its terms; it does not grant rights to third-party material not owned by project contributors. Dokimasia remains an unmodified, read-only reference and is not a runtime dependency.

The public GitHub repository and fresh public-clone workflow remain pending. This report does not claim public-release acceptance complete.
