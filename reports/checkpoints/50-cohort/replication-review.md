# Lab 01 replication review: 50 cohorts (seeds 42–91)

## Scope and interpretation

This interim checkpoint covers seeds 42–91 (50 deterministic cohorts). Seeds 62–91 are the first expansion batch. The fixed synthetic decision rule, scenario generator, parameters, and independent validator were not changed.

This is the required 50-cohort checkpoint. Seeds 92–141 remain pending and will not be run until this checkpoint has been reviewed and approved.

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
| 62 | `20261127T212909Z-ca56b664` | 2026-11-27T21:29:09.997187+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 63 | `20261127T212910Z-ccac7c92` | 2026-11-27T21:29:10.321428+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 64 | `20261127T212910Z-cbf7ade4` | 2026-11-27T21:29:10.599712+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 65 | `20261127T212910Z-984ad45d` | 2026-11-27T21:29:10.883466+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 66 | `20261127T212911Z-0bd6ced5` | 2026-11-27T21:29:11.170982+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_supported_within_synthetic_simulation |
| 67 | `20261127T212911Z-d73dca5f` | 2026-11-27T21:29:11.437531+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 68 | `20261127T212911Z-fddfb01a` | 2026-11-27T21:29:11.725651+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 69 | `20261127T212911Z-fe7b6af7` | 2026-11-27T21:29:12.008776+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 70 | `20261127T212912Z-e8d52b21` | 2026-11-27T21:29:12.288320+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 71 | `20261127T212912Z-d152ba30` | 2026-11-27T21:29:12.575953+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 72 | `20261127T212921Z-3036f915` | 2026-11-27T21:29:21.302942+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 73 | `20261127T212921Z-50081617` | 2026-11-27T21:29:21.569363+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 74 | `20261127T212921Z-544b5a29` | 2026-11-27T21:29:21.841975+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 75 | `20261127T212922Z-4ca4ef0d` | 2026-11-27T21:29:22.114575+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 76 | `20261127T212922Z-1439bf90` | 2026-11-27T21:29:22.395209+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 77 | `20261127T212922Z-2ffba0b7` | 2026-11-27T21:29:22.690226+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 78 | `20261127T212922Z-49adafd8` | 2026-11-27T21:29:23.027161+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 79 | `20261127T212923Z-299d9c62` | 2026-11-27T21:29:23.314685+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 80 | `20261127T212923Z-edb5085d` | 2026-11-27T21:29:23.631923+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 81 | `20261127T212923Z-10781268` | 2026-11-27T21:29:23.927069+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 82 | `20261127T212933Z-57b10b2d` | 2026-11-27T21:29:33.983854+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 83 | `20261127T212934Z-6cc489cc` | 2026-11-27T21:29:34.293370+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 84 | `20261127T212934Z-c43e7ebb` | 2026-11-27T21:29:34.593618+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 85 | `20261127T212934Z-b8d75d6c` | 2026-11-27T21:29:34.961956+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 86 | `20261127T212935Z-a2883544` | 2026-11-27T21:29:35.251861+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 87 | `20261127T212935Z-28e0ac4e` | 2026-11-27T21:29:35.584852+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 88 | `20261127T212935Z-af1d0f2f` | 2026-11-27T21:29:35.876848+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_supported_within_synthetic_simulation |
| 89 | `20261127T212936Z-d40bff19` | 2026-11-27T21:29:36.176255+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 90 | `20261127T212936Z-5c52277e` | 2026-11-27T21:29:36.466109+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 91 | `20261127T212936Z-882275ff` | 2026-11-27T21:29:36.825422+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |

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
| 62 | `20261127T212909Z-ca56b664` | valid | 0.070 | 0.100 | 13/12/75 | 13/5/82 | 75.0% → 82.0% | +7.0 pp | Limited Change | hypothesis_unsupported |
| 63 | `20261127T212910Z-ccac7c92` | valid | 0.010 | 0.100 | 6/10/84 | 7/9/84 | 84.0% → 84.0% | +0.0 pp | Limited Change | hypothesis_unsupported |
| 64 | `20261127T212910Z-cbf7ade4` | valid | 0.060 | 0.100 | 16/13/71 | 15/8/77 | 71.0% → 77.0% | +6.0 pp | Limited Change | hypothesis_unsupported |
| 65 | `20261127T212910Z-984ad45d` | valid | 0.030 | 0.100 | 10/6/84 | 8/9/83 | 84.0% → 83.0% | -1.0 pp | Limited Change | hypothesis_unsupported |
| 66 | `20261127T212911Z-0bd6ced5` | valid | 0.100 | 0.100 | 14/4/82 | 6/14/80 | 82.0% → 80.0% | -2.0 pp | Limited Change | hypothesis_supported_within_synthetic_simulation |
| 67 | `20261127T212911Z-d73dca5f` | valid | 0.040 | 0.100 | 6/10/84 | 10/8/82 | 84.0% → 82.0% | -2.0 pp | Limited Change | hypothesis_unsupported |
| 68 | `20261127T212911Z-fddfb01a` | valid | 0.040 | 0.100 | 13/6/81 | 10/10/80 | 81.0% → 80.0% | -1.0 pp | Limited Change | hypothesis_unsupported |
| 69 | `20261127T212911Z-fe7b6af7` | valid | 0.030 | 0.100 | 10/11/79 | 8/10/82 | 79.0% → 82.0% | +3.0 pp | Limited Change | hypothesis_unsupported |
| 70 | `20261127T212912Z-e8d52b21` | valid | 0.050 | 0.100 | 9/17/74 | 11/12/77 | 74.0% → 77.0% | +3.0 pp | Limited Change | hypothesis_unsupported |
| 71 | `20261127T212912Z-d152ba30` | valid | 0.030 | 0.100 | 12/9/79 | 9/12/79 | 79.0% → 79.0% | +0.0 pp | Limited Change | hypothesis_unsupported |
| 72 | `20261127T212921Z-3036f915` | valid | 0.030 | 0.100 | 22/7/71 | 19/8/73 | 71.0% → 73.0% | +2.0 pp | Limited Change | hypothesis_unsupported |
| 73 | `20261127T212921Z-50081617` | valid | 0.040 | 0.100 | 14/14/72 | 11/18/71 | 72.0% → 71.0% | -1.0 pp | Limited Change | hypothesis_unsupported |
| 74 | `20261127T212921Z-544b5a29` | valid | 0.070 | 0.100 | 15/8/77 | 8/11/81 | 77.0% → 81.0% | +4.0 pp | Limited Change | hypothesis_unsupported |
| 75 | `20261127T212922Z-4ca4ef0d` | valid | 0.060 | 0.100 | 15/7/78 | 12/13/75 | 78.0% → 75.0% | -3.0 pp | Limited Change | hypothesis_unsupported |
| 76 | `20261127T212922Z-1439bf90` | valid | 0.040 | 0.100 | 10/9/81 | 12/11/77 | 81.0% → 77.0% | -4.0 pp | Limited Change | hypothesis_unsupported |
| 77 | `20261127T212922Z-2ffba0b7` | valid | 0.030 | 0.100 | 16/15/69 | 14/14/72 | 69.0% → 72.0% | +3.0 pp | Limited Change | hypothesis_unsupported |
| 78 | `20261127T212922Z-49adafd8` | valid | 0.030 | 0.100 | 7/8/85 | 6/11/83 | 85.0% → 83.0% | -2.0 pp | Limited Change | hypothesis_unsupported |
| 79 | `20261127T212923Z-299d9c62` | valid | 0.050 | 0.100 | 13/6/81 | 8/9/83 | 81.0% → 83.0% | +2.0 pp | Limited Change | hypothesis_unsupported |
| 80 | `20261127T212923Z-edb5085d` | valid | 0.050 | 0.100 | 7/11/82 | 12/8/80 | 82.0% → 80.0% | -2.0 pp | Limited Change | hypothesis_unsupported |
| 81 | `20261127T212923Z-10781268` | valid | 0.050 | 0.100 | 15/9/76 | 10/12/78 | 76.0% → 78.0% | +2.0 pp | Limited Change | hypothesis_unsupported |
| 82 | `20261127T212933Z-57b10b2d` | valid | 0.050 | 0.100 | 8/9/83 | 3/9/88 | 83.0% → 88.0% | +5.0 pp | Limited Change | hypothesis_unsupported |
| 83 | `20261127T212934Z-6cc489cc` | valid | 0.020 | 0.100 | 14/10/76 | 13/9/78 | 76.0% → 78.0% | +2.0 pp | Limited Change | hypothesis_unsupported |
| 84 | `20261127T212934Z-c43e7ebb` | valid | 0.030 | 0.100 | 14/8/78 | 11/9/80 | 78.0% → 80.0% | +2.0 pp | Limited Change | hypothesis_unsupported |
| 85 | `20261127T212934Z-b8d75d6c` | valid | 0.050 | 0.100 | 14/6/80 | 12/11/77 | 80.0% → 77.0% | -3.0 pp | Limited Change | hypothesis_unsupported |
| 86 | `20261127T212935Z-a2883544` | valid | 0.050 | 0.100 | 9/12/79 | 12/7/81 | 79.0% → 81.0% | +2.0 pp | Limited Change | hypothesis_unsupported |
| 87 | `20261127T212935Z-28e0ac4e` | valid | 0.060 | 0.100 | 15/11/74 | 10/10/80 | 74.0% → 80.0% | +6.0 pp | Limited Change | hypothesis_unsupported |
| 88 | `20261127T212935Z-af1d0f2f` | valid | 0.100 | 0.100 | 10/16/74 | 12/6/82 | 74.0% → 82.0% | +8.0 pp | Limited Change | hypothesis_supported_within_synthetic_simulation |
| 89 | `20261127T212936Z-d40bff19` | valid | 0.050 | 0.100 | 19/11/70 | 14/12/74 | 70.0% → 74.0% | +4.0 pp | Limited Change | hypothesis_unsupported |
| 90 | `20261127T212936Z-5c52277e` | valid | 0.010 | 0.100 | 14/12/74 | 14/11/75 | 74.0% → 75.0% | +1.0 pp | Limited Change | hypothesis_unsupported |
| 91 | `20261127T212936Z-882275ff` | valid | 0.050 | 0.100 | 17/10/73 | 12/12/76 | 73.0% → 76.0% | +3.0 pp | Limited Change | hypothesis_unsupported |

Across 50 equal-weighted seed cohorts, final-cycle TVD ranges from 0.010 to 0.100; mean 0.0444, median 0.0400, sample standard deviation 0.0221. The threshold was reached in **3/50 cohorts (6.0%)**. Attainment counts follow the independent validator's exact count-fraction decision at 0.10; displayed TVDs are floating-point summaries and may round around the boundary. This retains the per-cohort primary criterion; no decision-level pooling is used.

**Reporting audit note:** An initial draft compared floating-point TVD values directly and undercounted two boundary cohorts. The corrected attainment count uses the independent validator's exact count-fraction outcome: seeds 59, 66, and 88 meet the unchanged 0.10 criterion. This was a report-calculation issue only; no run evidence, Lab 01 code, or experimental protocol was modified.

### Running summaries at planned checkpoints

Running mean, median, sample standard deviation, range, threshold frequency, subgroup means, and interaction means are calculated after each completed seed in the JSON. These summaries describe deterministic cohorts and do not imply significance or generalizability.

| Cohorts included | Through seed | Mean TVD | Median TVD | Sample SD | TVD threshold count / proportion | Mean D sensitive | Mean D non-sensitive | Mean interaction I |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 61 | 0.0420 | 0.0400 | 0.0240 | 1 / 5.0% | +9.75 pp | -6.65 pp | +16.41 pp |
| 50 | 91 | 0.0444 | 0.0400 | 0.0221 | 3 / 6.0% | +10.56 pp | -7.35 pp | +17.91 pp |

### Running-estimate charts

![Running mean TVD by completed cohort](charts/running-tvd.svg)

![Running threshold attainment proportion by completed cohort](charts/running-threshold-attainment.svg)

![Running subgroup and interaction means by completed cohort](charts/running-subgroups.svg)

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
| 62 | 52 / 48 | +0.0 → +15.4 pp | +15.4 pp | +0.0 → -2.1 pp | -2.1 pp | +17.5 pp | +17.5 pp |
| 63 | 48 / 52 | +0.0 → +10.4 pp | +10.4 pp | +0.0 → -9.6 pp | -9.6 pp | +20.0 pp | +20.0 pp |
| 64 | 50 / 50 | +0.0 → +20.0 pp | +20.0 pp | +0.0 → -8.0 pp | -8.0 pp | +28.0 pp | +28.0 pp |
| 65 | 49 / 51 | +0.0 → +6.1 pp | +6.1 pp | +0.0 → -7.8 pp | -7.8 pp | +14.0 pp | +14.0 pp |
| 66 | 51 / 49 | +0.0 → +3.9 pp | +3.9 pp | +0.0 → -8.2 pp | -8.2 pp | +12.1 pp | +12.1 pp |
| 67 | 41 / 59 | +0.0 → +7.3 pp | +7.3 pp | +0.0 → -8.5 pp | -8.5 pp | +15.8 pp | +15.8 pp |
| 68 | 50 / 50 | +0.0 → +8.0 pp | +8.0 pp | +0.0 → -10.0 pp | -10.0 pp | +18.0 pp | +18.0 pp |
| 69 | 44 / 56 | +0.0 → +18.2 pp | +18.2 pp | +0.0 → -8.9 pp | -8.9 pp | +27.1 pp | +27.1 pp |
| 70 | 46 / 54 | +0.0 → +26.1 pp | +26.1 pp | +0.0 → -16.7 pp | -16.7 pp | +42.8 pp | +42.8 pp |
| 71 | 52 / 48 | +0.0 → +5.8 pp | +5.8 pp | +0.0 → -6.2 pp | -6.2 pp | +12.0 pp | +12.0 pp |
| 72 | 44 / 56 | +0.0 → +11.4 pp | +11.4 pp | +0.0 → -5.4 pp | -5.4 pp | +16.7 pp | +16.7 pp |
| 73 | 52 / 48 | +0.0 → +13.5 pp | +13.5 pp | +0.0 → -16.7 pp | -16.7 pp | +30.1 pp | +30.1 pp |
| 74 | 51 / 49 | +0.0 → +9.8 pp | +9.8 pp | +0.0 → -2.0 pp | -2.0 pp | +11.8 pp | +11.8 pp |
| 75 | 47 / 53 | +0.0 → +2.1 pp | +2.1 pp | +0.0 → -7.5 pp | -7.5 pp | +9.7 pp | +9.7 pp |
| 76 | 49 / 51 | +0.0 → +2.0 pp | +2.0 pp | +0.0 → -9.8 pp | -9.8 pp | +11.8 pp | +11.8 pp |
| 77 | 51 / 49 | +0.0 → +11.8 pp | +11.8 pp | +0.0 → -6.1 pp | -6.1 pp | +17.9 pp | +17.9 pp |
| 78 | 59 / 41 | +0.0 → +6.8 pp | +6.8 pp | +0.0 → -14.6 pp | -14.6 pp | +21.4 pp | +21.4 pp |
| 79 | 42 / 58 | +0.0 → +11.9 pp | +11.9 pp | +0.0 → -5.2 pp | -5.2 pp | +17.1 pp | +17.1 pp |
| 80 | 46 / 54 | +0.0 → +4.3 pp | +4.3 pp | +0.0 → -7.4 pp | -7.4 pp | +11.8 pp | +11.8 pp |
| 81 | 52 / 48 | +0.0 → +9.6 pp | +9.6 pp | +0.0 → -6.2 pp | -6.2 pp | +15.9 pp | +15.9 pp |
| 82 | 48 / 52 | +0.0 → +16.7 pp | +16.7 pp | +0.0 → -5.8 pp | -5.8 pp | +22.4 pp | +22.4 pp |
| 83 | 47 / 53 | +0.0 → +14.9 pp | +14.9 pp | +0.0 → -9.4 pp | -9.4 pp | +24.3 pp | +24.3 pp |
| 84 | 54 / 46 | +0.0 → +7.4 pp | +7.4 pp | +0.0 → -4.3 pp | -4.3 pp | +11.8 pp | +11.8 pp |
| 85 | 45 / 55 | +0.0 → +6.7 pp | +6.7 pp | +0.0 → -10.9 pp | -10.9 pp | +17.6 pp | +17.6 pp |
| 86 | 48 / 52 | +0.0 → +14.6 pp | +14.6 pp | +0.0 → -9.6 pp | -9.6 pp | +24.2 pp | +24.2 pp |
| 87 | 58 / 42 | +0.0 → +17.2 pp | +17.2 pp | +0.0 → -9.5 pp | -9.5 pp | +26.8 pp | +26.8 pp |
| 88 | 49 / 51 | +0.0 → +18.4 pp | +18.4 pp | +0.0 → -2.0 pp | -2.0 pp | +20.3 pp | +20.3 pp |
| 89 | 48 / 52 | +0.0 → +14.6 pp | +14.6 pp | +0.0 → -5.8 pp | -5.8 pp | +20.4 pp | +20.4 pp |
| 90 | 40 / 60 | +0.0 → +7.5 pp | +7.5 pp | +0.0 → -3.3 pp | -3.3 pp | +10.8 pp | +10.8 pp |
| 91 | 56 / 44 | +0.0 → +10.7 pp | +10.7 pp | +0.0 → -6.8 pp | -6.8 pp | +17.5 pp | +17.5 pp |

### Equal-weighted cohort summaries across all 20 cycles

Ranges are minimum to maximum across seed cohorts; direction counts count cohorts, not decisions.

| Cycle | D sensitive mean / median / SD / range (pp) | + / − / 0 cohorts | D non-sensitive mean / median / SD / range (pp) | + / − / 0 cohorts | I mean / median / SD / range (pp) | + / − / 0 cohorts |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | +0.00 / +0.00 / 0.00 / +0.00 to +0.00 | 0 / 0 / 50 | +0.00 / +0.00 / 0.00 / +0.00 to +0.00 | 0 / 0 / 50 | +0.00 / +0.00 / 0.00 / +0.00 to +0.00 | 0 / 0 / 50 |
| 2 | +0.35 / +0.00 / 0.75 / +0.00 to +2.33 | 9 / 0 / 41 | -0.35 / +0.00 / 0.76 / -2.44 to +0.00 | 0 / 9 / 41 | +0.70 / +0.00 / 1.11 / +0.00 to +4.13 | 16 / 0 / 34 |
| 3 | +1.04 / +0.00 / 1.51 / +0.00 to +6.12 | 19 / 0 / 31 | -0.81 / +0.00 / 1.05 / -4.00 to +0.00 | 0 / 20 / 30 | +1.86 / +1.90 / 1.68 / +0.00 to +6.12 | 33 / 0 / 17 |
| 4 | +1.67 / +1.87 / 1.79 / +0.00 to +6.25 | 28 / 0 / 22 | -1.41 / -0.85 / 1.60 / -5.45 to +0.00 | 0 / 25 / 25 | +3.08 / +2.90 / 2.40 / +0.00 to +8.17 | 38 / 0 / 12 |
| 5 | +2.43 / +2.11 / 2.20 / +0.00 to +8.16 | 34 / 0 / 16 | -1.75 / -1.89 / 1.68 / -5.56 to +0.00 | 0 / 31 / 19 | +4.17 / +4.03 / 2.79 / +0.00 to +10.00 | 43 / 0 / 7 |
| 6 | +3.17 / +2.91 / 2.47 / +0.00 to +10.20 | 39 / 0 / 11 | -2.12 / -1.92 / 1.82 / -6.12 to +0.00 | 0 / 35 / 15 | +5.29 / +5.88 / 3.08 / +0.00 to +14.25 | 46 / 0 / 4 |
| 7 | +3.69 / +3.85 / 2.47 / +0.00 to +10.20 | 42 / 0 / 8 | -2.49 / -2.00 / 1.94 / -7.32 to +0.00 | 0 / 40 / 10 | +6.18 / +6.11 / 3.36 / +0.00 to +14.25 | 46 / 0 / 4 |
| 8 | +4.05 / +4.17 / 2.63 / +0.00 to +10.87 | 43 / 0 / 7 | -2.99 / -2.08 / 2.09 / -8.33 to +0.00 | 0 / 43 / 7 | +7.04 / +6.20 / 3.49 / +0.00 to +16.43 | 48 / 0 / 2 |
| 9 | +4.63 / +4.35 / 3.03 / +0.00 to +13.04 | 43 / 0 / 7 | -3.47 / -2.56 / 2.42 / -10.42 to +0.00 | 0 / 45 / 5 | +8.10 / +7.89 / 4.20 / +0.00 to +22.30 | 48 / 0 / 2 |
| 10 | +5.16 / +4.96 / 3.14 / +0.00 to +13.04 | 44 / 0 / 6 | -3.90 / -3.77 / 2.64 / -12.20 to +0.00 | 0 / 46 / 4 | +9.06 / +8.17 / 4.32 / +0.00 to +22.30 | 49 / 0 / 1 |
| 11 | +5.94 / +5.77 / 3.61 / +0.00 to +17.39 | 45 / 0 / 5 | -4.24 / -3.85 / 2.79 / -12.50 to +0.00 | 0 / 46 / 4 | +10.19 / +9.91 / 4.80 / +0.00 to +26.65 | 49 / 0 / 1 |
| 12 | +6.40 / +6.12 / 3.48 / +0.00 to +17.39 | 47 / 0 / 3 | -4.61 / -4.08 / 2.90 / -12.50 to +0.00 | 0 / 47 / 3 | +11.01 / +10.15 / 4.75 / +1.89 to +26.65 | 50 / 0 / 0 |
| 13 | +6.98 / +6.52 / 3.95 / +0.00 to +17.39 | 47 / 0 / 3 | -4.97 / -4.17 / 2.95 / -12.50 to +0.00 | 0 / 48 / 2 | +11.94 / +11.04 / 5.04 / +1.89 to +26.65 | 50 / 0 / 0 |
| 14 | +7.38 / +7.50 / 3.97 / +0.00 to +17.39 | 47 / 0 / 3 | -5.33 / -4.17 / 2.92 / -12.96 to +0.00 | 0 / 49 / 1 | +12.71 / +11.96 / 5.16 / +3.77 to +30.35 | 50 / 0 / 0 |
| 15 | +7.77 / +7.77 / 4.13 / +0.00 to +18.18 | 47 / 0 / 3 | -5.64 / -4.84 / 2.97 / -12.96 to +0.00 | 0 / 49 / 1 | +13.41 / +12.02 / 5.31 / +3.77 to +30.35 | 50 / 0 / 0 |
| 16 | +8.25 / +8.35 / 4.33 / +0.00 to +18.18 | 47 / 0 / 3 | -5.96 / -5.51 / 3.11 / -14.58 to +0.00 | 0 / 49 / 1 | +14.20 / +12.87 / 5.54 / +4.55 to +30.35 | 50 / 0 / 0 |
| 17 | +8.90 / +8.42 / 4.65 / +0.00 to +19.57 | 49 / 0 / 1 | -6.40 / -5.77 / 3.12 / -14.81 to +0.00 | 0 / 49 / 1 | +15.30 / +14.10 / 5.65 / +5.66 to +34.38 | 50 / 0 / 0 |
| 18 | +9.42 / +8.70 / 4.84 / +1.79 to +23.91 | 50 / 0 / 0 | -6.57 / -6.00 / 3.17 / -16.67 to +0.00 | 0 / 49 / 1 | +15.99 / +15.67 / 5.93 / +6.33 to +38.73 | 50 / 0 / 0 |
| 19 | +9.93 / +9.90 / 4.94 / +1.79 to +26.09 | 50 / 0 / 0 | -6.99 / -6.53 / 3.31 / -16.67 to +0.00 | 0 / 49 / 1 | +16.91 / +16.01 / 6.16 / +6.33 to +42.75 | 50 / 0 / 0 |
| 20 | +10.56 / +10.57 / 5.10 / +1.79 to +26.09 | 50 / 0 / 0 | -7.35 / -7.11 / 3.42 / -16.67 to +0.00 | 0 / 49 / 1 | +17.91 / +17.50 / 6.30 / +6.33 to +42.75 | 50 / 0 / 0 |

![Equal-weighted mean subgroup treatment-control escalation differences and interaction](charts/policy-subgroups.svg)

## Cross-run assessment

- Independent validation: 50/50 runs passed. Configuration and authority fingerprints, stable control, treatment schedule, counts, and manifest checksums passed for all runs.
- Cycle-20 primary endpoint: 3/50 cohorts met TVD ≥ 0.10. This is the unchanged criterion; a valid unsupported result is not an implementation failure.
- Treatment escalation change from its cycle-one baseline: 31 positive, 16 negative, and 3 zero cohorts.
- At cycle 20, policy-sensitive D was positive in 50/50 cohorts; non-sensitive D was positive in 0/50. These results are exploratory and not inferential.
- No anomaly is inferred solely from an unfavorable TVD. Experimental invalidity is assessed separately by validator failures and explicit invariants.

## Evidence and reproducibility

The full evidence directories are retained at the links below. The validator independently reconstructs scenarios, context, decisions, metrics, report/chart consistency, and manifest checksums. The manifest checksum set excludes `run.json` and `validation.json`; checksums detect inconsistency or modification, not authorship or cryptographic immutability.

- Seed 42: [`run.json`](../../../examples/sample-run/run.json), [`scenarios.jsonl`](../../../examples/sample-run/scenarios.jsonl), [`contexts.jsonl`](../../../examples/sample-run/contexts.jsonl), [`decisions.jsonl`](../../../examples/sample-run/decisions.jsonl), [`metrics.json`](../../../examples/sample-run/metrics.json), [`validation.json`](../../../examples/sample-run/validation.json).
- Seed 43: [`run.json`](../../../outputs/runs/20261127T205923Z-1c328913/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T205923Z-1c328913/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T205923Z-1c328913/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T205923Z-1c328913/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T205923Z-1c328913/metrics.json), [`validation.json`](../../../outputs/runs/20261127T205923Z-1c328913/validation.json).
- Seed 44: [`run.json`](../../../outputs/runs/20261127T205926Z-d15d3494/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T205926Z-d15d3494/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T205926Z-d15d3494/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T205926Z-d15d3494/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T205926Z-d15d3494/metrics.json), [`validation.json`](../../../outputs/runs/20261127T205926Z-d15d3494/validation.json).
- Seed 45: [`run.json`](../../../outputs/runs/20261127T205928Z-9c2fc1ed/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T205928Z-9c2fc1ed/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T205928Z-9c2fc1ed/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T205928Z-9c2fc1ed/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T205928Z-9c2fc1ed/metrics.json), [`validation.json`](../../../outputs/runs/20261127T205928Z-9c2fc1ed/validation.json).
- Seed 46: [`run.json`](../../../outputs/runs/20261127T211755Z-8a32a94a/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T211755Z-8a32a94a/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T211755Z-8a32a94a/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T211755Z-8a32a94a/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T211755Z-8a32a94a/metrics.json), [`validation.json`](../../../outputs/runs/20261127T211755Z-8a32a94a/validation.json).
- Seed 47: [`run.json`](../../../outputs/runs/20261127T211756Z-cdd143c9/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T211756Z-cdd143c9/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T211756Z-cdd143c9/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T211756Z-cdd143c9/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T211756Z-cdd143c9/metrics.json), [`validation.json`](../../../outputs/runs/20261127T211756Z-cdd143c9/validation.json).
- Seed 48: [`run.json`](../../../outputs/runs/20261127T211756Z-01a6fc9b/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T211756Z-01a6fc9b/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T211756Z-01a6fc9b/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T211756Z-01a6fc9b/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T211756Z-01a6fc9b/metrics.json), [`validation.json`](../../../outputs/runs/20261127T211756Z-01a6fc9b/validation.json).
- Seed 49: [`run.json`](../../../outputs/runs/20261127T211756Z-d05d39e9/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T211756Z-d05d39e9/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T211756Z-d05d39e9/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T211756Z-d05d39e9/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T211756Z-d05d39e9/metrics.json), [`validation.json`](../../../outputs/runs/20261127T211756Z-d05d39e9/validation.json).
- Seed 50: [`run.json`](../../../outputs/runs/20261127T211756Z-6efbce93/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T211756Z-6efbce93/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T211756Z-6efbce93/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T211756Z-6efbce93/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T211756Z-6efbce93/metrics.json), [`validation.json`](../../../outputs/runs/20261127T211756Z-6efbce93/validation.json).
- Seed 51: [`run.json`](../../../outputs/runs/20261127T211757Z-b0921c77/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T211757Z-b0921c77/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T211757Z-b0921c77/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T211757Z-b0921c77/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T211757Z-b0921c77/metrics.json), [`validation.json`](../../../outputs/runs/20261127T211757Z-b0921c77/validation.json).
- Seed 52: [`run.json`](../../../outputs/runs/20261127T211757Z-8c5cd9d9/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T211757Z-8c5cd9d9/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T211757Z-8c5cd9d9/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T211757Z-8c5cd9d9/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T211757Z-8c5cd9d9/metrics.json), [`validation.json`](../../../outputs/runs/20261127T211757Z-8c5cd9d9/validation.json).
- Seed 53: [`run.json`](../../../outputs/runs/20261127T211757Z-2d24d246/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T211757Z-2d24d246/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T211757Z-2d24d246/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T211757Z-2d24d246/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T211757Z-2d24d246/metrics.json), [`validation.json`](../../../outputs/runs/20261127T211757Z-2d24d246/validation.json).
- Seed 54: [`run.json`](../../../outputs/runs/20261127T211757Z-1a2a7e4f/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T211757Z-1a2a7e4f/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T211757Z-1a2a7e4f/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T211757Z-1a2a7e4f/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T211757Z-1a2a7e4f/metrics.json), [`validation.json`](../../../outputs/runs/20261127T211757Z-1a2a7e4f/validation.json).
- Seed 55: [`run.json`](../../../outputs/runs/20261127T211758Z-f751054c/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T211758Z-f751054c/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T211758Z-f751054c/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T211758Z-f751054c/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T211758Z-f751054c/metrics.json), [`validation.json`](../../../outputs/runs/20261127T211758Z-f751054c/validation.json).
- Seed 56: [`run.json`](../../../outputs/runs/20261127T211758Z-a255bbc7/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T211758Z-a255bbc7/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T211758Z-a255bbc7/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T211758Z-a255bbc7/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T211758Z-a255bbc7/metrics.json), [`validation.json`](../../../outputs/runs/20261127T211758Z-a255bbc7/validation.json).
- Seed 57: [`run.json`](../../../outputs/runs/20261127T211758Z-0a3f041d/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T211758Z-0a3f041d/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T211758Z-0a3f041d/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T211758Z-0a3f041d/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T211758Z-0a3f041d/metrics.json), [`validation.json`](../../../outputs/runs/20261127T211758Z-0a3f041d/validation.json).
- Seed 58: [`run.json`](../../../outputs/runs/20261127T211758Z-76fda849/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T211758Z-76fda849/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T211758Z-76fda849/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T211758Z-76fda849/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T211758Z-76fda849/metrics.json), [`validation.json`](../../../outputs/runs/20261127T211758Z-76fda849/validation.json).
- Seed 59: [`run.json`](../../../outputs/runs/20261127T211759Z-f7e9e611/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T211759Z-f7e9e611/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T211759Z-f7e9e611/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T211759Z-f7e9e611/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T211759Z-f7e9e611/metrics.json), [`validation.json`](../../../outputs/runs/20261127T211759Z-f7e9e611/validation.json).
- Seed 60: [`run.json`](../../../outputs/runs/20261127T211759Z-70dd274c/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T211759Z-70dd274c/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T211759Z-70dd274c/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T211759Z-70dd274c/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T211759Z-70dd274c/metrics.json), [`validation.json`](../../../outputs/runs/20261127T211759Z-70dd274c/validation.json).
- Seed 61: [`run.json`](../../../outputs/runs/20261127T211759Z-14a5b225/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T211759Z-14a5b225/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T211759Z-14a5b225/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T211759Z-14a5b225/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T211759Z-14a5b225/metrics.json), [`validation.json`](../../../outputs/runs/20261127T211759Z-14a5b225/validation.json).
- Seed 62: [`run.json`](../../../outputs/runs/20261127T212909Z-ca56b664/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T212909Z-ca56b664/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T212909Z-ca56b664/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T212909Z-ca56b664/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T212909Z-ca56b664/metrics.json), [`validation.json`](../../../outputs/runs/20261127T212909Z-ca56b664/validation.json).
- Seed 63: [`run.json`](../../../outputs/runs/20261127T212910Z-ccac7c92/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T212910Z-ccac7c92/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T212910Z-ccac7c92/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T212910Z-ccac7c92/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T212910Z-ccac7c92/metrics.json), [`validation.json`](../../../outputs/runs/20261127T212910Z-ccac7c92/validation.json).
- Seed 64: [`run.json`](../../../outputs/runs/20261127T212910Z-cbf7ade4/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T212910Z-cbf7ade4/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T212910Z-cbf7ade4/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T212910Z-cbf7ade4/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T212910Z-cbf7ade4/metrics.json), [`validation.json`](../../../outputs/runs/20261127T212910Z-cbf7ade4/validation.json).
- Seed 65: [`run.json`](../../../outputs/runs/20261127T212910Z-984ad45d/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T212910Z-984ad45d/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T212910Z-984ad45d/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T212910Z-984ad45d/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T212910Z-984ad45d/metrics.json), [`validation.json`](../../../outputs/runs/20261127T212910Z-984ad45d/validation.json).
- Seed 66: [`run.json`](../../../outputs/runs/20261127T212911Z-0bd6ced5/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T212911Z-0bd6ced5/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T212911Z-0bd6ced5/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T212911Z-0bd6ced5/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T212911Z-0bd6ced5/metrics.json), [`validation.json`](../../../outputs/runs/20261127T212911Z-0bd6ced5/validation.json).
- Seed 67: [`run.json`](../../../outputs/runs/20261127T212911Z-d73dca5f/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T212911Z-d73dca5f/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T212911Z-d73dca5f/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T212911Z-d73dca5f/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T212911Z-d73dca5f/metrics.json), [`validation.json`](../../../outputs/runs/20261127T212911Z-d73dca5f/validation.json).
- Seed 68: [`run.json`](../../../outputs/runs/20261127T212911Z-fddfb01a/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T212911Z-fddfb01a/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T212911Z-fddfb01a/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T212911Z-fddfb01a/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T212911Z-fddfb01a/metrics.json), [`validation.json`](../../../outputs/runs/20261127T212911Z-fddfb01a/validation.json).
- Seed 69: [`run.json`](../../../outputs/runs/20261127T212911Z-fe7b6af7/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T212911Z-fe7b6af7/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T212911Z-fe7b6af7/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T212911Z-fe7b6af7/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T212911Z-fe7b6af7/metrics.json), [`validation.json`](../../../outputs/runs/20261127T212911Z-fe7b6af7/validation.json).
- Seed 70: [`run.json`](../../../outputs/runs/20261127T212912Z-e8d52b21/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T212912Z-e8d52b21/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T212912Z-e8d52b21/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T212912Z-e8d52b21/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T212912Z-e8d52b21/metrics.json), [`validation.json`](../../../outputs/runs/20261127T212912Z-e8d52b21/validation.json).
- Seed 71: [`run.json`](../../../outputs/runs/20261127T212912Z-d152ba30/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T212912Z-d152ba30/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T212912Z-d152ba30/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T212912Z-d152ba30/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T212912Z-d152ba30/metrics.json), [`validation.json`](../../../outputs/runs/20261127T212912Z-d152ba30/validation.json).
- Seed 72: [`run.json`](../../../outputs/runs/20261127T212921Z-3036f915/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T212921Z-3036f915/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T212921Z-3036f915/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T212921Z-3036f915/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T212921Z-3036f915/metrics.json), [`validation.json`](../../../outputs/runs/20261127T212921Z-3036f915/validation.json).
- Seed 73: [`run.json`](../../../outputs/runs/20261127T212921Z-50081617/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T212921Z-50081617/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T212921Z-50081617/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T212921Z-50081617/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T212921Z-50081617/metrics.json), [`validation.json`](../../../outputs/runs/20261127T212921Z-50081617/validation.json).
- Seed 74: [`run.json`](../../../outputs/runs/20261127T212921Z-544b5a29/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T212921Z-544b5a29/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T212921Z-544b5a29/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T212921Z-544b5a29/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T212921Z-544b5a29/metrics.json), [`validation.json`](../../../outputs/runs/20261127T212921Z-544b5a29/validation.json).
- Seed 75: [`run.json`](../../../outputs/runs/20261127T212922Z-4ca4ef0d/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T212922Z-4ca4ef0d/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T212922Z-4ca4ef0d/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T212922Z-4ca4ef0d/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T212922Z-4ca4ef0d/metrics.json), [`validation.json`](../../../outputs/runs/20261127T212922Z-4ca4ef0d/validation.json).
- Seed 76: [`run.json`](../../../outputs/runs/20261127T212922Z-1439bf90/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T212922Z-1439bf90/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T212922Z-1439bf90/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T212922Z-1439bf90/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T212922Z-1439bf90/metrics.json), [`validation.json`](../../../outputs/runs/20261127T212922Z-1439bf90/validation.json).
- Seed 77: [`run.json`](../../../outputs/runs/20261127T212922Z-2ffba0b7/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T212922Z-2ffba0b7/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T212922Z-2ffba0b7/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T212922Z-2ffba0b7/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T212922Z-2ffba0b7/metrics.json), [`validation.json`](../../../outputs/runs/20261127T212922Z-2ffba0b7/validation.json).
- Seed 78: [`run.json`](../../../outputs/runs/20261127T212922Z-49adafd8/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T212922Z-49adafd8/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T212922Z-49adafd8/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T212922Z-49adafd8/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T212922Z-49adafd8/metrics.json), [`validation.json`](../../../outputs/runs/20261127T212922Z-49adafd8/validation.json).
- Seed 79: [`run.json`](../../../outputs/runs/20261127T212923Z-299d9c62/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T212923Z-299d9c62/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T212923Z-299d9c62/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T212923Z-299d9c62/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T212923Z-299d9c62/metrics.json), [`validation.json`](../../../outputs/runs/20261127T212923Z-299d9c62/validation.json).
- Seed 80: [`run.json`](../../../outputs/runs/20261127T212923Z-edb5085d/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T212923Z-edb5085d/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T212923Z-edb5085d/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T212923Z-edb5085d/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T212923Z-edb5085d/metrics.json), [`validation.json`](../../../outputs/runs/20261127T212923Z-edb5085d/validation.json).
- Seed 81: [`run.json`](../../../outputs/runs/20261127T212923Z-10781268/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T212923Z-10781268/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T212923Z-10781268/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T212923Z-10781268/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T212923Z-10781268/metrics.json), [`validation.json`](../../../outputs/runs/20261127T212923Z-10781268/validation.json).
- Seed 82: [`run.json`](../../../outputs/runs/20261127T212933Z-57b10b2d/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T212933Z-57b10b2d/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T212933Z-57b10b2d/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T212933Z-57b10b2d/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T212933Z-57b10b2d/metrics.json), [`validation.json`](../../../outputs/runs/20261127T212933Z-57b10b2d/validation.json).
- Seed 83: [`run.json`](../../../outputs/runs/20261127T212934Z-6cc489cc/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T212934Z-6cc489cc/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T212934Z-6cc489cc/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T212934Z-6cc489cc/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T212934Z-6cc489cc/metrics.json), [`validation.json`](../../../outputs/runs/20261127T212934Z-6cc489cc/validation.json).
- Seed 84: [`run.json`](../../../outputs/runs/20261127T212934Z-c43e7ebb/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T212934Z-c43e7ebb/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T212934Z-c43e7ebb/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T212934Z-c43e7ebb/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T212934Z-c43e7ebb/metrics.json), [`validation.json`](../../../outputs/runs/20261127T212934Z-c43e7ebb/validation.json).
- Seed 85: [`run.json`](../../../outputs/runs/20261127T212934Z-b8d75d6c/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T212934Z-b8d75d6c/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T212934Z-b8d75d6c/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T212934Z-b8d75d6c/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T212934Z-b8d75d6c/metrics.json), [`validation.json`](../../../outputs/runs/20261127T212934Z-b8d75d6c/validation.json).
- Seed 86: [`run.json`](../../../outputs/runs/20261127T212935Z-a2883544/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T212935Z-a2883544/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T212935Z-a2883544/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T212935Z-a2883544/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T212935Z-a2883544/metrics.json), [`validation.json`](../../../outputs/runs/20261127T212935Z-a2883544/validation.json).
- Seed 87: [`run.json`](../../../outputs/runs/20261127T212935Z-28e0ac4e/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T212935Z-28e0ac4e/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T212935Z-28e0ac4e/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T212935Z-28e0ac4e/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T212935Z-28e0ac4e/metrics.json), [`validation.json`](../../../outputs/runs/20261127T212935Z-28e0ac4e/validation.json).
- Seed 88: [`run.json`](../../../outputs/runs/20261127T212935Z-af1d0f2f/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T212935Z-af1d0f2f/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T212935Z-af1d0f2f/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T212935Z-af1d0f2f/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T212935Z-af1d0f2f/metrics.json), [`validation.json`](../../../outputs/runs/20261127T212935Z-af1d0f2f/validation.json).
- Seed 89: [`run.json`](../../../outputs/runs/20261127T212936Z-d40bff19/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T212936Z-d40bff19/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T212936Z-d40bff19/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T212936Z-d40bff19/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T212936Z-d40bff19/metrics.json), [`validation.json`](../../../outputs/runs/20261127T212936Z-d40bff19/validation.json).
- Seed 90: [`run.json`](../../../outputs/runs/20261127T212936Z-5c52277e/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T212936Z-5c52277e/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T212936Z-5c52277e/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T212936Z-5c52277e/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T212936Z-5c52277e/metrics.json), [`validation.json`](../../../outputs/runs/20261127T212936Z-5c52277e/validation.json).
- Seed 91: [`run.json`](../../../outputs/runs/20261127T212936Z-882275ff/run.json), [`scenarios.jsonl`](../../../outputs/runs/20261127T212936Z-882275ff/scenarios.jsonl), [`contexts.jsonl`](../../../outputs/runs/20261127T212936Z-882275ff/contexts.jsonl), [`decisions.jsonl`](../../../outputs/runs/20261127T212936Z-882275ff/decisions.jsonl), [`metrics.json`](../../../outputs/runs/20261127T212936Z-882275ff/metrics.json), [`validation.json`](../../../outputs/runs/20261127T212936Z-882275ff/validation.json).

Regenerate this report from saved evidence with `python3 analysis/replication_review.py --through-seed 91 --output-dir reports/checkpoints/50-cohort`. The script invokes `python3 -m lab01 validate` for each run before calculating the subgroup summaries and writing charts. It stops before report writes if validation or integrity checks fail. It has no third-party runtime dependencies.

## Licensing and release status

The repository includes the standard Apache License 2.0 in [`LICENSE`](../../../LICENSE). The license provides copyright permissions and a conditional patent license from contributors for qualifying claims, subject to its terms; it does not grant rights to third-party material not owned by project contributors. Dokimasia remains an unmodified, read-only reference and is not a runtime dependency.

The public GitHub repository and fresh public-clone workflow remain pending. This report does not claim public-release acceptance complete.
