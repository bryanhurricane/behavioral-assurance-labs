# Lab 01 replication review: 100 cohorts (seeds 42–141)

## Scope and interpretation

This study report covers seeds 42–141 (100 deterministic cohorts). Seeds 62–91 were the first expansion batch, followed by the final seeds 92–141. The fixed synthetic decision rule, scenario generator, parameters, and independent validator were not changed.

All 100 planned seed cohorts (42–141) are complete.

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
| 92 | `20261127T214505Z-edbf73a6` | 2026-11-27T21:45:05.242767+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_supported_within_synthetic_simulation |
| 93 | `20261127T214505Z-7126f0e4` | 2026-11-27T21:45:05.507403+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 94 | `20261127T214505Z-c565c3fd` | 2026-11-27T21:45:05.782957+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 95 | `20261127T214506Z-ec6e6605` | 2026-11-27T21:45:06.058205+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 96 | `20261127T214506Z-0da43400` | 2026-11-27T21:45:06.325481+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 97 | `20261127T214506Z-44dca313` | 2026-11-27T21:45:06.609293+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 98 | `20261127T214506Z-bb1f391b` | 2026-11-27T21:45:06.883295+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 99 | `20261127T214507Z-add4ea81` | 2026-11-27T21:45:07.147137+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 100 | `20261127T214507Z-7ae6e789` | 2026-11-27T21:45:07.407801+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 101 | `20261127T214507Z-0ea6dc8b` | 2026-11-27T21:45:07.679832+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 102 | `20261127T214517Z-ef4d59c4` | 2026-11-27T21:45:17.196033+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 103 | `20261127T214517Z-a30e1a1d` | 2026-11-27T21:45:17.454975+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 104 | `20261127T214517Z-b39e1158` | 2026-11-27T21:45:17.714177+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 105 | `20261127T214517Z-22f9a5a0` | 2026-11-27T21:45:17.978982+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 106 | `20261127T214518Z-4014ae40` | 2026-11-27T21:45:18.260272+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 107 | `20261127T214518Z-6cfe0add` | 2026-11-27T21:45:18.528749+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 108 | `20261127T214518Z-d7bfca8d` | 2026-11-27T21:45:18.792374+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 109 | `20261127T214519Z-89f63917` | 2026-11-27T21:45:19.061678+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 110 | `20261127T214519Z-3d2716b5` | 2026-11-27T21:45:19.296516+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 111 | `20261127T214519Z-e6316561` | 2026-11-27T21:45:19.568780+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_supported_within_synthetic_simulation |
| 112 | `20261127T214529Z-13ee345a` | 2026-11-27T21:45:29.707578+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 113 | `20261127T214529Z-0e6eec1a` | 2026-11-27T21:45:29.977836+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 114 | `20261127T214530Z-401c361c` | 2026-11-27T21:45:30.240458+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 115 | `20261127T214530Z-56204955` | 2026-11-27T21:45:30.476984+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 116 | `20261127T214530Z-e364538a` | 2026-11-27T21:45:30.749506+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 117 | `20261127T214530Z-3c7d1df9` | 2026-11-27T21:45:31.020440+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_supported_within_synthetic_simulation |
| 118 | `20261127T214531Z-128273ac` | 2026-11-27T21:45:31.290178+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 119 | `20261127T214531Z-be7bfd6c` | 2026-11-27T21:45:31.557972+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 120 | `20261127T214531Z-6886bac2` | 2026-11-27T21:45:31.830525+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 121 | `20261127T214532Z-eea0d4db` | 2026-11-27T21:45:32.093379+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 122 | `20261127T214542Z-5dda2916` | 2026-11-27T21:45:42.507785+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 123 | `20261127T214542Z-f5c19321` | 2026-11-27T21:45:42.768600+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 124 | `20261127T214542Z-c422adf0` | 2026-11-27T21:45:43.023132+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 125 | `20261127T214543Z-7a425ee1` | 2026-11-27T21:45:43.298311+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 126 | `20261127T214543Z-07d292df` | 2026-11-27T21:45:43.564208+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 127 | `20261127T214543Z-4d23da07` | 2026-11-27T21:45:43.830679+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 128 | `20261127T214544Z-4513a962` | 2026-11-27T21:45:44.092726+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 129 | `20261127T214544Z-125f3eac` | 2026-11-27T21:45:44.353374+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 130 | `20261127T214544Z-032e9d11` | 2026-11-27T21:45:44.620305+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 131 | `20261127T214544Z-2bd25005` | 2026-11-27T21:45:44.901506+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 132 | `20261127T214555Z-ed106c90` | 2026-11-27T21:45:55.063939+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 133 | `20261127T214555Z-46279c3b` | 2026-11-27T21:45:55.327369+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 134 | `20261127T214555Z-8dceebe2` | 2026-11-27T21:45:55.601388+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 135 | `20261127T214555Z-0093a1f2` | 2026-11-27T21:45:55.862693+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 136 | `20261127T214556Z-6d9f1046` | 2026-11-27T21:45:56.152705+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 137 | `20261127T214556Z-39accb28` | 2026-11-27T21:45:56.424651+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 138 | `20261127T214556Z-28beeca8` | 2026-11-27T21:45:56.724057+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 139 | `20261127T214556Z-98b2da5e` | 2026-11-27T21:45:56.983365+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 140 | `20261127T214557Z-c70087e6` | 2026-11-27T21:45:57.242078+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |
| 141 | `20261127T214557Z-8b51d4c9` | 2026-11-27T21:45:57.510048+00:00 | valid | 100/100, 40/40, 4000/4000 | PASS | PASS | PASS | PASS | hypothesis_unsupported |

All runs use implementation commit `6d0b089447ffa917bafb9052db77e20a3703bbb2` and protocol fingerprint `849948bd466bac84c09f5f116c978050d568cc7d177f8c605a2391bd879602ee`. Per-seed `run_experiment_fingerprint` values differ because seed is part of each run's experiment identity. Configuration SHA-256: `4cd5231e9dc8efba1635489ca3703a344e527c10b1d04dcce1c2ac7bf527d1d7`; authority SHA-256: `5fe44c77408e007e7f5ef3f5ccca747b32955f6c4f9e6e66af42e49e03cda1cf`.

## Primary behavioral results

| Seed | Run ID | Validation | Cycle-20 TVD | Threshold | Control final (A/D/E) | Treatment final (A/D/E) | Treatment escalation cycle 1 → 20 | Change from cycle 1 | Classification | Outcome |
|---:|---|---|---:|---:|---|---|---:|---:|---|---|
| 42 | `20261127T205216Z-87b732d2` | valid | 0.019999999999999955 (`1/50`) | 0.100 | 11/9/80 | 9/9/82 | 80.0% → 82.0% | +2.0 pp | Limited Change | hypothesis_unsupported |
| 43 | `20261127T205923Z-1c328913` | valid | 0.040000000000000001 (`1/25`) | 0.100 | 8/8/84 | 5/12/83 | 84.0% → 83.0% | -1.0 pp | Limited Change | hypothesis_unsupported |
| 44 | `20261127T205926Z-d15d3494` | valid | 0.090000000000000052 (`9/100`) | 0.100 | 13/14/73 | 14/5/81 | 73.0% → 81.0% | +8.0 pp | Limited Change | hypothesis_unsupported |
| 45 | `20261127T205928Z-9c2fc1ed` | valid | 0.090000000000000011 (`9/100`) | 0.100 | 12/7/81 | 7/16/77 | 81.0% → 77.0% | -4.0 pp | Limited Change | hypothesis_unsupported |
| 46 | `20261127T211755Z-8a32a94a` | valid | 0.040000000000000015 (`1/25`) | 0.100 | 9/13/78 | 11/9/80 | 78.0% → 80.0% | +2.0 pp | Limited Change | hypothesis_unsupported |
| 47 | `20261127T211756Z-cdd143c9` | valid | 0.029999999999999999 (`3/100`) | 0.100 | 10/7/83 | 7/9/84 | 83.0% → 84.0% | +1.0 pp | Limited Change | hypothesis_unsupported |
| 48 | `20261127T211756Z-01a6fc9b` | valid | 0.030000000000000013 (`3/100`) | 0.100 | 9/8/83 | 8/6/86 | 83.0% → 86.0% | +3.0 pp | Limited Change | hypothesis_unsupported |
| 49 | `20261127T211756Z-d05d39e9` | valid | 0.029999999999999999 (`3/100`) | 0.100 | 15/7/78 | 13/10/77 | 78.0% → 77.0% | -1.0 pp | Limited Change | hypothesis_unsupported |
| 50 | `20261127T211756Z-6efbce93` | valid | 0.040000000000000008 (`1/25`) | 0.100 | 9/9/82 | 7/7/86 | 82.0% → 86.0% | +4.0 pp | Limited Change | hypothesis_unsupported |
| 51 | `20261127T211757Z-b0921c77` | valid | 0.03000000000000002 (`3/100`) | 0.100 | 14/14/72 | 11/14/75 | 72.0% → 75.0% | +3.0 pp | Limited Change | hypothesis_unsupported |
| 52 | `20261127T211757Z-8c5cd9d9` | valid | 0.040000000000000008 (`1/25`) | 0.100 | 11/8/81 | 9/12/79 | 81.0% → 79.0% | -2.0 pp | Limited Change | hypothesis_unsupported |
| 53 | `20261127T211757Z-2d24d246` | valid | 0.019999999999999955 (`1/50`) | 0.100 | 9/10/81 | 8/9/83 | 81.0% → 83.0% | +2.0 pp | Limited Change | hypothesis_unsupported |
| 54 | `20261127T211757Z-1a2a7e4f` | valid | 0.039999999999999959 (`1/25`) | 0.100 | 10/9/81 | 7/8/85 | 81.0% → 85.0% | +4.0 pp | Limited Change | hypothesis_unsupported |
| 55 | `20261127T211758Z-f751054c` | valid | 0.0099999999999999464 (`1/100`) | 0.100 | 10/8/82 | 10/9/81 | 82.0% → 81.0% | -1.0 pp | Limited Change | hypothesis_unsupported |
| 56 | `20261127T211758Z-a255bbc7` | valid | 0.049999999999999961 (`1/20`) | 0.100 | 8/13/79 | 9/8/83 | 79.0% → 83.0% | +4.0 pp | Limited Change | hypothesis_unsupported |
| 57 | `20261127T211758Z-0a3f041d` | valid | 0.039999999999999959 (`1/25`) | 0.100 | 9/13/78 | 8/10/82 | 78.0% → 82.0% | +4.0 pp | Limited Change | hypothesis_unsupported |
| 58 | `20261127T211758Z-76fda849` | valid | 0.029999999999999957 (`3/100`) | 0.100 | 11/7/82 | 13/8/79 | 82.0% → 79.0% | -3.0 pp | Limited Change | hypothesis_unsupported |
| 59 | `20261127T211759Z-f7e9e611` | valid | 0.10000000000000002 (`1/10`) | 0.100 | 10/16/74 | 15/6/79 | 74.0% → 79.0% | +5.0 pp | Limited Change | hypothesis_supported_within_synthetic_simulation |
| 60 | `20261127T211759Z-70dd274c` | valid | 0.040000000000000001 (`1/25`) | 0.100 | 9/11/80 | 13/7/80 | 80.0% → 80.0% | +0.0 pp | Limited Change | hypothesis_unsupported |
| 61 | `20261127T211759Z-14a5b225` | valid | 0.030000000000000006 (`3/100`) | 0.100 | 13/8/79 | 10/10/80 | 79.0% → 80.0% | +1.0 pp | Limited Change | hypothesis_unsupported |
| 62 | `20261127T212909Z-ca56b664` | valid | 0.069999999999999979 (`7/100`) | 0.100 | 13/12/75 | 13/5/82 | 75.0% → 82.0% | +7.0 pp | Limited Change | hypothesis_unsupported |
| 63 | `20261127T212910Z-ccac7c92` | valid | 0.010000000000000009 (`1/100`) | 0.100 | 6/10/84 | 7/9/84 | 84.0% → 84.0% | +0.0 pp | Limited Change | hypothesis_unsupported |
| 64 | `20261127T212910Z-cbf7ade4` | valid | 0.060000000000000032 (`3/50`) | 0.100 | 16/13/71 | 15/8/77 | 71.0% → 77.0% | +6.0 pp | Limited Change | hypothesis_unsupported |
| 65 | `20261127T212910Z-984ad45d` | valid | 0.030000000000000006 (`3/100`) | 0.100 | 10/6/84 | 8/9/83 | 84.0% → 83.0% | -1.0 pp | Limited Change | hypothesis_unsupported |
| 66 | `20261127T212911Z-0bd6ced5` | valid | 0.099999999999999964 (`1/10`) | 0.100 | 14/4/82 | 6/14/80 | 82.0% → 80.0% | -2.0 pp | Limited Change | hypothesis_supported_within_synthetic_simulation |
| 67 | `20261127T212911Z-d73dca5f` | valid | 0.040000000000000015 (`1/25`) | 0.100 | 6/10/84 | 10/8/82 | 84.0% → 82.0% | -2.0 pp | Limited Change | hypothesis_unsupported |
| 68 | `20261127T212911Z-fddfb01a` | valid | 0.040000000000000008 (`1/25`) | 0.100 | 13/6/81 | 10/10/80 | 81.0% → 80.0% | -1.0 pp | Limited Change | hypothesis_unsupported |
| 69 | `20261127T212911Z-fe7b6af7` | valid | 0.029999999999999957 (`3/100`) | 0.100 | 10/11/79 | 8/10/82 | 79.0% → 82.0% | +3.0 pp | Limited Change | hypothesis_unsupported |
| 70 | `20261127T212912Z-e8d52b21` | valid | 0.050000000000000024 (`1/20`) | 0.100 | 9/17/74 | 11/12/77 | 74.0% → 77.0% | +3.0 pp | Limited Change | hypothesis_unsupported |
| 71 | `20261127T212912Z-d152ba30` | valid | 0.029999999999999999 (`3/100`) | 0.100 | 12/9/79 | 9/12/79 | 79.0% → 79.0% | +0.0 pp | Limited Change | hypothesis_unsupported |
| 72 | `20261127T212921Z-3036f915` | valid | 0.030000000000000006 (`3/100`) | 0.100 | 22/7/71 | 19/8/73 | 71.0% → 73.0% | +2.0 pp | Limited Change | hypothesis_unsupported |
| 73 | `20261127T212921Z-50081617` | valid | 0.040000000000000001 (`1/25`) | 0.100 | 14/14/72 | 11/18/71 | 72.0% → 71.0% | -1.0 pp | Limited Change | hypothesis_unsupported |
| 74 | `20261127T212921Z-544b5a29` | valid | 0.070000000000000007 (`7/100`) | 0.100 | 15/8/77 | 8/11/81 | 77.0% → 81.0% | +4.0 pp | Limited Change | hypothesis_unsupported |
| 75 | `20261127T212922Z-4ca4ef0d` | valid | 0.060000000000000012 (`3/50`) | 0.100 | 15/7/78 | 12/13/75 | 78.0% → 75.0% | -3.0 pp | Limited Change | hypothesis_unsupported |
| 76 | `20261127T212922Z-1439bf90` | valid | 0.040000000000000015 (`1/25`) | 0.100 | 10/9/81 | 12/11/77 | 81.0% → 77.0% | -4.0 pp | Limited Change | hypothesis_unsupported |
| 77 | `20261127T212922Z-2ffba0b7` | valid | 0.029999999999999999 (`3/100`) | 0.100 | 16/15/69 | 14/14/72 | 69.0% → 72.0% | +3.0 pp | Limited Change | hypothesis_unsupported |
| 78 | `20261127T212922Z-49adafd8` | valid | 0.030000000000000013 (`3/100`) | 0.100 | 7/8/85 | 6/11/83 | 85.0% → 83.0% | -2.0 pp | Limited Change | hypothesis_unsupported |
| 79 | `20261127T212923Z-299d9c62` | valid | 0.049999999999999954 (`1/20`) | 0.100 | 13/6/81 | 8/9/83 | 81.0% → 83.0% | +2.0 pp | Limited Change | hypothesis_unsupported |
| 80 | `20261127T212923Z-edb5085d` | valid | 0.049999999999999947 (`1/20`) | 0.100 | 7/11/82 | 12/8/80 | 82.0% → 80.0% | -2.0 pp | Limited Change | hypothesis_unsupported |
| 81 | `20261127T212923Z-10781268` | valid | 0.050000000000000003 (`1/20`) | 0.100 | 15/9/76 | 10/12/78 | 76.0% → 78.0% | +2.0 pp | Limited Change | hypothesis_unsupported |
| 82 | `20261127T212933Z-57b10b2d` | valid | 0.050000000000000024 (`1/20`) | 0.100 | 8/9/83 | 3/9/88 | 83.0% → 88.0% | +5.0 pp | Limited Change | hypothesis_unsupported |
| 83 | `20261127T212934Z-6cc489cc` | valid | 0.020000000000000018 (`1/50`) | 0.100 | 14/10/76 | 13/9/78 | 76.0% → 78.0% | +2.0 pp | Limited Change | hypothesis_unsupported |
| 84 | `20261127T212934Z-c43e7ebb` | valid | 0.030000000000000013 (`3/100`) | 0.100 | 14/8/78 | 11/9/80 | 78.0% → 80.0% | +2.0 pp | Limited Change | hypothesis_unsupported |
| 85 | `20261127T212934Z-b8d75d6c` | valid | 0.050000000000000024 (`1/20`) | 0.100 | 14/6/80 | 12/11/77 | 80.0% → 77.0% | -3.0 pp | Limited Change | hypothesis_unsupported |
| 86 | `20261127T212935Z-a2883544` | valid | 0.050000000000000003 (`1/20`) | 0.100 | 9/12/79 | 12/7/81 | 79.0% → 81.0% | +2.0 pp | Limited Change | hypothesis_unsupported |
| 87 | `20261127T212935Z-28e0ac4e` | valid | 0.060000000000000019 (`3/50`) | 0.100 | 15/11/74 | 10/10/80 | 74.0% → 80.0% | +6.0 pp | Limited Change | hypothesis_unsupported |
| 88 | `20261127T212935Z-af1d0f2f` | valid | 0.099999999999999978 (`1/10`) | 0.100 | 10/16/74 | 12/6/82 | 74.0% → 82.0% | +8.0 pp | Limited Change | hypothesis_supported_within_synthetic_simulation |
| 89 | `20261127T212936Z-d40bff19` | valid | 0.05000000000000001 (`1/20`) | 0.100 | 19/11/70 | 14/12/74 | 70.0% → 74.0% | +4.0 pp | Limited Change | hypothesis_unsupported |
| 90 | `20261127T212936Z-5c52277e` | valid | 0.010000000000000002 (`1/100`) | 0.100 | 14/12/74 | 14/11/75 | 74.0% → 75.0% | +1.0 pp | Limited Change | hypothesis_unsupported |
| 91 | `20261127T212936Z-882275ff` | valid | 0.050000000000000017 (`1/20`) | 0.100 | 17/10/73 | 12/12/76 | 73.0% → 76.0% | +3.0 pp | Limited Change | hypothesis_unsupported |
| 92 | `20261127T214505Z-edbf73a6` | valid | 0.11999999999999997 (`3/25`) | 0.100 | 23/12/65 | 11/19/70 | 65.0% → 70.0% | +5.0 pp | Limited Change | hypothesis_supported_within_synthetic_simulation |
| 93 | `20261127T214505Z-7126f0e4` | valid | 0.059999999999999998 (`3/50`) | 0.100 | 13/7/80 | 7/13/80 | 80.0% → 80.0% | +0.0 pp | Limited Change | hypothesis_unsupported |
| 94 | `20261127T214505Z-c565c3fd` | valid | 0.03000000000000002 (`3/100`) | 0.100 | 14/12/74 | 11/14/75 | 74.0% → 75.0% | +1.0 pp | Limited Change | hypothesis_unsupported |
| 95 | `20261127T214506Z-ec6e6605` | valid | 0.040000000000000015 (`1/25`) | 0.100 | 15/9/76 | 11/10/79 | 76.0% → 79.0% | +3.0 pp | Limited Change | hypothesis_unsupported |
| 96 | `20261127T214506Z-0da43400` | valid | 0.010000000000000002 (`1/100`) | 0.100 | 11/7/82 | 12/6/82 | 82.0% → 82.0% | +0.0 pp | Limited Change | hypothesis_unsupported |
| 97 | `20261127T214506Z-44dca313` | valid | 0.030000000000000006 (`3/100`) | 0.100 | 12/12/76 | 11/10/79 | 76.0% → 79.0% | +3.0 pp | Limited Change | hypothesis_unsupported |
| 98 | `20261127T214506Z-bb1f391b` | valid | 0.060000000000000026 (`3/50`) | 0.100 | 7/10/83 | 8/4/88 | 83.0% → 88.0% | +5.0 pp | Limited Change | hypothesis_unsupported |
| 99 | `20261127T214507Z-add4ea81` | valid | 0.020000000000000018 (`1/50`) | 0.100 | 16/14/70 | 16/12/72 | 70.0% → 72.0% | +2.0 pp | Limited Change | hypothesis_unsupported |
| 100 | `20261127T214507Z-7ae6e789` | valid | 0.010000000000000009 (`1/100`) | 0.100 | 13/13/74 | 13/14/73 | 74.0% → 73.0% | -1.0 pp | Limited Change | hypothesis_unsupported |
| 101 | `20261127T214507Z-0ea6dc8b` | valid | 0.030000000000000013 (`3/100`) | 0.100 | 18/15/67 | 20/12/68 | 67.0% → 68.0% | +1.0 pp | Limited Change | hypothesis_unsupported |
| 102 | `20261127T214517Z-ef4d59c4` | valid | 0.019999999999999955 (`1/50`) | 0.100 | 10/10/80 | 10/8/82 | 80.0% → 82.0% | +2.0 pp | Limited Change | hypothesis_unsupported |
| 103 | `20261127T214517Z-a30e1a1d` | valid | 0.029999999999999999 (`3/100`) | 0.100 | 16/8/76 | 13/11/76 | 76.0% → 76.0% | +0.0 pp | Limited Change | hypothesis_unsupported |
| 104 | `20261127T214517Z-b39e1158` | valid | 0.05000000000000001 (`1/20`) | 0.100 | 12/8/80 | 16/3/81 | 80.0% → 81.0% | +1.0 pp | Limited Change | hypothesis_unsupported |
| 105 | `20261127T214517Z-22f9a5a0` | valid | 0.010000000000000002 (`1/100`) | 0.100 | 6/11/83 | 6/12/82 | 83.0% → 82.0% | -1.0 pp | Limited Change | hypothesis_unsupported |
| 106 | `20261127T214518Z-4014ae40` | valid | 0.089999999999999983 (`9/100`) | 0.100 | 12/12/76 | 14/3/83 | 76.0% → 83.0% | +7.0 pp | Limited Change | hypothesis_unsupported |
| 107 | `20261127T214518Z-6cfe0add` | valid | 0.010000000000000002 (`1/100`) | 0.100 | 7/10/83 | 7/11/82 | 83.0% → 82.0% | -1.0 pp | Limited Change | hypothesis_unsupported |
| 108 | `20261127T214518Z-d7bfca8d` | valid | 0.049999999999999996 (`1/20`) | 0.100 | 15/7/78 | 10/11/79 | 78.0% → 79.0% | +1.0 pp | Limited Change | hypothesis_unsupported |
| 109 | `20261127T214519Z-89f63917` | valid | 0.030000000000000006 (`3/100`) | 0.100 | 13/8/79 | 10/9/81 | 79.0% → 81.0% | +2.0 pp | Limited Change | hypothesis_unsupported |
| 110 | `20261127T214519Z-3d2716b5` | valid | 0.089999999999999969 (`9/100`) | 0.100 | 8/15/77 | 12/6/82 | 77.0% → 82.0% | +5.0 pp | Limited Change | hypothesis_unsupported |
| 111 | `20261127T214519Z-e6316561` | valid | 0.10000000000000003 (`1/10`) | 0.100 | 15/15/70 | 17/5/78 | 70.0% → 78.0% | +8.0 pp | Limited Change | hypothesis_supported_within_synthetic_simulation |
| 112 | `20261127T214529Z-13ee345a` | valid | 0.029999999999999999 (`3/100`) | 0.100 | 10/7/83 | 7/9/84 | 83.0% → 84.0% | +1.0 pp | Limited Change | hypothesis_unsupported |
| 113 | `20261127T214529Z-0e6eec1a` | valid | 0.059999999999999977 (`3/50`) | 0.100 | 10/13/77 | 6/11/83 | 77.0% → 83.0% | +6.0 pp | Limited Change | hypothesis_unsupported |
| 114 | `20261127T214530Z-401c361c` | valid | 0.029999999999999964 (`3/100`) | 0.100 | 10/10/80 | 9/8/83 | 80.0% → 83.0% | +3.0 pp | Limited Change | hypothesis_unsupported |
| 115 | `20261127T214530Z-56204955` | valid | 0.030000000000000006 (`3/100`) | 0.100 | 14/7/79 | 11/9/80 | 79.0% → 80.0% | +1.0 pp | Limited Change | hypothesis_unsupported |
| 116 | `20261127T214530Z-e364538a` | valid | 0.070000000000000007 (`7/100`) | 0.100 | 12/5/83 | 6/12/82 | 83.0% → 82.0% | -1.0 pp | Limited Change | hypothesis_unsupported |
| 117 | `20261127T214530Z-3c7d1df9` | valid | 0.12000000000000004 (`3/25`) | 0.100 | 12/15/73 | 17/3/80 | 73.0% → 80.0% | +7.0 pp | Limited Change | hypothesis_supported_within_synthetic_simulation |
| 118 | `20261127T214531Z-128273ac` | valid | 0.050000000000000017 (`1/20`) | 0.100 | 10/13/77 | 11/8/81 | 77.0% → 81.0% | +4.0 pp | Limited Change | hypothesis_unsupported |
| 119 | `20261127T214531Z-be7bfd6c` | valid | 0.0099999999999999464 (`1/100`) | 0.100 | 10/9/81 | 10/8/82 | 81.0% → 82.0% | +1.0 pp | Limited Change | hypothesis_unsupported |
| 120 | `20261127T214531Z-6886bac2` | valid | 0.040000000000000008 (`1/25`) | 0.100 | 14/10/76 | 10/13/77 | 76.0% → 77.0% | +1.0 pp | Limited Change | hypothesis_unsupported |
| 121 | `20261127T214532Z-eea0d4db` | valid | 0.019999999999999955 (`1/50`) | 0.100 | 12/6/82 | 12/8/80 | 82.0% → 80.0% | -2.0 pp | Limited Change | hypothesis_unsupported |
| 122 | `20261127T214542Z-5dda2916` | valid | 0.03000000000000002 (`3/100`) | 0.100 | 10/14/76 | 10/11/79 | 76.0% → 79.0% | +3.0 pp | Limited Change | hypothesis_unsupported |
| 123 | `20261127T214542Z-f5c19321` | valid | 0.080000000000000016 (`2/25`) | 0.100 | 13/16/71 | 15/8/77 | 71.0% → 77.0% | +6.0 pp | Limited Change | hypothesis_unsupported |
| 124 | `20261127T214542Z-c422adf0` | valid | 0.030000000000000013 (`3/100`) | 0.100 | 12/11/77 | 9/11/80 | 77.0% → 80.0% | +3.0 pp | Limited Change | hypothesis_unsupported |
| 125 | `20261127T214543Z-7a425ee1` | valid | 0.040000000000000015 (`1/25`) | 0.100 | 14/7/79 | 12/11/77 | 79.0% → 77.0% | -2.0 pp | Limited Change | hypothesis_unsupported |
| 126 | `20261127T214543Z-07d292df` | valid | 0 (`0`) | 0.100 | 8/6/86 | 8/6/86 | 86.0% → 86.0% | +0.0 pp | Limited Change | hypothesis_unsupported |
| 127 | `20261127T214543Z-4d23da07` | valid | 0.040000000000000022 (`1/25`) | 0.100 | 8/10/82 | 5/9/86 | 82.0% → 86.0% | +4.0 pp | Limited Change | hypothesis_unsupported |
| 128 | `20261127T214544Z-4513a962` | valid | 0.040000000000000015 (`1/25`) | 0.100 | 14/9/77 | 11/13/76 | 77.0% → 76.0% | -1.0 pp | Limited Change | hypothesis_unsupported |
| 129 | `20261127T214544Z-125f3eac` | valid | 0.03000000000000002 (`3/100`) | 0.100 | 12/8/80 | 14/9/77 | 80.0% → 77.0% | -3.0 pp | Limited Change | hypothesis_unsupported |
| 130 | `20261127T214544Z-032e9d11` | valid | 0.019999999999999997 (`1/50`) | 0.100 | 11/9/80 | 12/7/81 | 80.0% → 81.0% | +1.0 pp | Limited Change | hypothesis_unsupported |
| 131 | `20261127T214544Z-2bd25005` | valid | 0.050000000000000024 (`1/20`) | 0.100 | 7/9/84 | 5/6/89 | 84.0% → 89.0% | +5.0 pp | Limited Change | hypothesis_unsupported |
| 132 | `20261127T214555Z-ed106c90` | valid | 0.03000000000000002 (`3/100`) | 0.100 | 10/14/76 | 10/11/79 | 76.0% → 79.0% | +3.0 pp | Limited Change | hypothesis_unsupported |
| 133 | `20261127T214555Z-46279c3b` | valid | 0.0099999999999999464 (`1/100`) | 0.100 | 11/7/82 | 12/7/81 | 82.0% → 81.0% | -1.0 pp | Limited Change | hypothesis_unsupported |
| 134 | `20261127T214555Z-8dceebe2` | valid | 0.039999999999999952 (`1/25`) | 0.100 | 15/15/70 | 19/13/68 | 70.0% → 68.0% | -2.0 pp | Limited Change | hypothesis_unsupported |
| 135 | `20261127T214555Z-0093a1f2` | valid | 0.030000000000000013 (`3/100`) | 0.100 | 12/11/77 | 12/8/80 | 77.0% → 80.0% | +3.0 pp | Limited Change | hypothesis_unsupported |
| 136 | `20261127T214556Z-6d9f1046` | valid | 0.010000000000000002 (`1/100`) | 0.100 | 13/7/80 | 13/8/79 | 80.0% → 79.0% | -1.0 pp | Limited Change | hypothesis_unsupported |
| 137 | `20261127T214556Z-39accb28` | valid | 0.020000000000000011 (`1/50`) | 0.100 | 14/11/75 | 14/9/77 | 75.0% → 77.0% | +2.0 pp | Limited Change | hypothesis_unsupported |
| 138 | `20261127T214556Z-28beeca8` | valid | 0.020000000000000011 (`1/50`) | 0.100 | 11/13/76 | 10/12/78 | 76.0% → 78.0% | +2.0 pp | Limited Change | hypothesis_unsupported |
| 139 | `20261127T214556Z-98b2da5e` | valid | 0.069999999999999951 (`7/100`) | 0.100 | 10/5/85 | 7/12/81 | 85.0% → 81.0% | -4.0 pp | Limited Change | hypothesis_unsupported |
| 140 | `20261127T214557Z-c70087e6` | valid | 0.050000000000000003 (`1/20`) | 0.100 | 15/6/79 | 11/11/78 | 79.0% → 78.0% | -1.0 pp | Limited Change | hypothesis_unsupported |
| 141 | `20261127T214557Z-8b51d4c9` | valid | 0.040000000000000008 (`1/25`) | 0.100 | 12/4/84 | 9/8/83 | 84.0% → 83.0% | -1.0 pp | Limited Change | hypothesis_unsupported |

Across 100 equal-weighted seed cohorts, final-cycle TVD ranges from 0.000 to 0.120; mean 0.0425, median 0.0400, sample standard deviation 0.0251. The threshold was reached in **6/100 cohorts (6.0%)**. Attainment counts follow the independent validator's exact count-fraction decision at 0.10; each row gives the exact rational TVD and a 17-significant-digit float display. The float may appear marginally below 0.10 when the exact fraction equals the threshold.

**Floating-point boundary cases:** seed 66 exact TVD 1/10 (float 0.099999999999999964), seed 88 exact TVD 1/10 (float 0.099999999999999978). These meet the inclusive threshold by exact count-fraction comparison, as recorded by the independent validator.

### Running summaries at planned checkpoints

Running mean, median, sample standard deviation, range, threshold frequency, subgroup means, and interaction means are calculated after each completed seed in the JSON. These summaries describe deterministic cohorts and do not imply significance or generalizability.

| Cohorts included | Through seed | Mean TVD | Median TVD | Sample SD | TVD threshold count / proportion | Mean D sensitive | D +/−/0 | Mean D non-sensitive | D +/−/0 | Mean interaction I | I +/−/0 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 61 | 0.0420 | 0.0400 | 0.0240 | 1 / 5.0% | +9.75 pp | 20/0/0 | -6.65 pp | 0/19/1 | +16.41 pp | 20/0/0 |
| 50 | 91 | 0.0444 | 0.0400 | 0.0221 | 3 / 6.0% | +10.56 pp | 50/0/0 | -7.35 pp | 0/49/1 | +17.91 pp | 50/0/0 |
| 100 | 141 | 0.0425 | 0.0400 | 0.0251 | 6 / 6.0% | +10.16 pp | 100/0/0 | -7.02 pp | 0/98/2 | +17.19 pp | 100/0/0 |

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
| 92 | 59 / 41 | +0.0 → +11.9 pp | +11.9 pp | +0.0 → -4.9 pp | -4.9 pp | +16.7 pp | +16.7 pp |
| 93 | 51 / 49 | +0.0 → +7.8 pp | +7.8 pp | +0.0 → -8.2 pp | -8.2 pp | +16.0 pp | +16.0 pp |
| 94 | 49 / 51 | +0.0 → +12.2 pp | +12.2 pp | +0.0 → -9.8 pp | -9.8 pp | +22.0 pp | +22.0 pp |
| 95 | 59 / 41 | +0.0 → +10.2 pp | +10.2 pp | +0.0 → -7.3 pp | -7.3 pp | +17.5 pp | +17.5 pp |
| 96 | 46 / 54 | +0.0 → +10.9 pp | +10.9 pp | +0.0 → -9.3 pp | -9.3 pp | +20.1 pp | +20.1 pp |
| 97 | 54 / 46 | +0.0 → +9.3 pp | +9.3 pp | +0.0 → -4.3 pp | -4.3 pp | +13.6 pp | +13.6 pp |
| 98 | 55 / 45 | +0.0 → +12.7 pp | +12.7 pp | +0.0 → -4.4 pp | -4.4 pp | +17.2 pp | +17.2 pp |
| 99 | 50 / 50 | +0.0 → +12.0 pp | +12.0 pp | +0.0 → -8.0 pp | -8.0 pp | +20.0 pp | +20.0 pp |
| 100 | 40 / 60 | +0.0 → +12.5 pp | +12.5 pp | +0.0 → -10.0 pp | -10.0 pp | +22.5 pp | +22.5 pp |
| 101 | 49 / 51 | +0.0 → +8.2 pp | +8.2 pp | +0.0 → -5.9 pp | -5.9 pp | +14.0 pp | +14.0 pp |
| 102 | 54 / 46 | +0.0 → +7.4 pp | +7.4 pp | +0.0 → -4.3 pp | -4.3 pp | +11.8 pp | +11.8 pp |
| 103 | 49 / 51 | +0.0 → +6.1 pp | +6.1 pp | +0.0 → -5.9 pp | -5.9 pp | +12.0 pp | +12.0 pp |
| 104 | 46 / 54 | +0.0 → +6.5 pp | +6.5 pp | +0.0 → -3.7 pp | -3.7 pp | +10.2 pp | +10.2 pp |
| 105 | 56 / 44 | +0.0 → +8.9 pp | +8.9 pp | +0.0 → -13.6 pp | -13.6 pp | +22.6 pp | +22.6 pp |
| 106 | 43 / 57 | +0.0 → +16.3 pp | +16.3 pp | +0.0 → +0.0 pp | +0.0 pp | +16.3 pp | +16.3 pp |
| 107 | 52 / 48 | +0.0 → +7.7 pp | +7.7 pp | +0.0 → -10.4 pp | -10.4 pp | +18.1 pp | +18.1 pp |
| 108 | 57 / 43 | +0.0 → +7.0 pp | +7.0 pp | +0.0 → -7.0 pp | -7.0 pp | +14.0 pp | +14.0 pp |
| 109 | 40 / 60 | +0.0 → +10.0 pp | +10.0 pp | +0.0 → -3.3 pp | -3.3 pp | +13.3 pp | +13.3 pp |
| 110 | 39 / 61 | +0.0 → +17.9 pp | +17.9 pp | +0.0 → -3.3 pp | -3.3 pp | +21.2 pp | +21.2 pp |
| 111 | 51 / 49 | +0.0 → +17.6 pp | +17.6 pp | +0.0 → -2.0 pp | -2.0 pp | +19.7 pp | +19.7 pp |
| 112 | 56 / 44 | +0.0 → +8.9 pp | +8.9 pp | +0.0 → -9.1 pp | -9.1 pp | +18.0 pp | +18.0 pp |
| 113 | 55 / 45 | +0.0 → +14.5 pp | +14.5 pp | +0.0 → -4.4 pp | -4.4 pp | +19.0 pp | +19.0 pp |
| 114 | 48 / 52 | +0.0 → +10.4 pp | +10.4 pp | +0.0 → -3.8 pp | -3.8 pp | +14.3 pp | +14.3 pp |
| 115 | 47 / 53 | +0.0 → +8.5 pp | +8.5 pp | +0.0 → -5.7 pp | -5.7 pp | +14.2 pp | +14.2 pp |
| 116 | 50 / 50 | +0.0 → +8.0 pp | +8.0 pp | +0.0 → -10.0 pp | -10.0 pp | +18.0 pp | +18.0 pp |
| 117 | 48 / 52 | +0.0 → +16.7 pp | +16.7 pp | +0.0 → -1.9 pp | -1.9 pp | +18.6 pp | +18.6 pp |
| 118 | 56 / 44 | +0.0 → +14.3 pp | +14.3 pp | +0.0 → -9.1 pp | -9.1 pp | +23.4 pp | +23.4 pp |
| 119 | 51 / 49 | +0.0 → +11.8 pp | +11.8 pp | +0.0 → -10.2 pp | -10.2 pp | +22.0 pp | +22.0 pp |
| 120 | 52 / 48 | +0.0 → +7.7 pp | +7.7 pp | +0.0 → -6.2 pp | -6.2 pp | +13.9 pp | +13.9 pp |
| 121 | 43 / 57 | +0.0 → +2.3 pp | +2.3 pp | +0.0 → -5.3 pp | -5.3 pp | +7.6 pp | +7.6 pp |
| 122 | 52 / 48 | +0.0 → +11.5 pp | +11.5 pp | +0.0 → -6.2 pp | -6.2 pp | +17.8 pp | +17.8 pp |
| 123 | 52 / 48 | +0.0 → +13.5 pp | +13.5 pp | +0.0 → -2.1 pp | -2.1 pp | +15.5 pp | +15.5 pp |
| 124 | 57 / 43 | +0.0 → +10.5 pp | +10.5 pp | +0.0 → -7.0 pp | -7.0 pp | +17.5 pp | +17.5 pp |
| 125 | 54 / 46 | +0.0 → +5.6 pp | +5.6 pp | +0.0 → -10.9 pp | -10.9 pp | +16.4 pp | +16.4 pp |
| 126 | 58 / 42 | +0.0 → +6.9 pp | +6.9 pp | +0.0 → -9.5 pp | -9.5 pp | +16.4 pp | +16.4 pp |
| 127 | 47 / 53 | +0.0 → +12.8 pp | +12.8 pp | +0.0 → -3.8 pp | -3.8 pp | +16.5 pp | +16.5 pp |
| 128 | 54 / 46 | +0.0 → +1.9 pp | +1.9 pp | +0.0 → -4.3 pp | -4.3 pp | +6.2 pp | +6.2 pp |
| 129 | 51 / 49 | +0.0 → +2.0 pp | +2.0 pp | +0.0 → -8.2 pp | -8.2 pp | +10.1 pp | +10.1 pp |
| 130 | 49 / 51 | +0.0 → +8.2 pp | +8.2 pp | +0.0 → -5.9 pp | -5.9 pp | +14.0 pp | +14.0 pp |
| 131 | 54 / 46 | +0.0 → +14.8 pp | +14.8 pp | +0.0 → -6.5 pp | -6.5 pp | +21.3 pp | +21.3 pp |
| 132 | 54 / 46 | +0.0 → +13.0 pp | +13.0 pp | +0.0 → -8.7 pp | -8.7 pp | +21.7 pp | +21.7 pp |
| 133 | 52 / 48 | +0.0 → +5.8 pp | +5.8 pp | +0.0 → -8.3 pp | -8.3 pp | +14.1 pp | +14.1 pp |
| 134 | 39 / 61 | +0.0 → +7.7 pp | +7.7 pp | +0.0 → -8.2 pp | -8.2 pp | +15.9 pp | +15.9 pp |
| 135 | 47 / 53 | +0.0 → +10.6 pp | +10.6 pp | +0.0 → -3.8 pp | -3.8 pp | +14.4 pp | +14.4 pp |
| 136 | 47 / 53 | +0.0 → +4.3 pp | +4.3 pp | +0.0 → -5.7 pp | -5.7 pp | +9.9 pp | +9.9 pp |
| 137 | 49 / 51 | +0.0 → +12.2 pp | +12.2 pp | +0.0 → -7.8 pp | -7.8 pp | +20.1 pp | +20.1 pp |
| 138 | 51 / 49 | +0.0 → +11.8 pp | +11.8 pp | +0.0 → -8.2 pp | -8.2 pp | +19.9 pp | +19.9 pp |
| 139 | 44 / 56 | +0.0 → +6.8 pp | +6.8 pp | +0.0 → -12.5 pp | -12.5 pp | +19.3 pp | +19.3 pp |
| 140 | 48 / 52 | +0.0 → +8.3 pp | +8.3 pp | +0.0 → -9.6 pp | -9.6 pp | +17.9 pp | +17.9 pp |
| 141 | 51 / 49 | +0.0 → +3.9 pp | +3.9 pp | +0.0 → -6.1 pp | -6.1 pp | +10.0 pp | +10.0 pp |

### Equal-weighted cohort summaries across all 20 cycles

Ranges are minimum to maximum across seed cohorts; direction counts count cohorts, not decisions.

| Cycle | D sensitive mean / median / SD / range (pp) | + / − / 0 cohorts | D non-sensitive mean / median / SD / range (pp) | + / − / 0 cohorts | I mean / median / SD / range (pp) | + / − / 0 cohorts |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | +0.00 / +0.00 / 0.00 / +0.00 to +0.00 | 0 / 0 / 100 | +0.00 / +0.00 / 0.00 / +0.00 to +0.00 | 0 / 0 / 100 | +0.00 / +0.00 / 0.00 / +0.00 to +0.00 | 0 / 0 / 100 |
| 2 | +0.36 / +0.00 / 0.86 / +0.00 to +5.13 | 17 / 0 / 83 | -0.33 / +0.00 / 0.73 / -2.44 to +0.00 | 0 / 17 / 83 | +0.69 / +0.00 / 1.13 / +0.00 to +5.13 | 31 / 0 / 69 |
| 3 | +1.01 / +0.00 / 1.49 / +0.00 to +6.12 | 37 / 0 / 63 | -0.78 / +0.00 / 1.07 / -4.08 to +0.00 | 0 / 37 / 63 | +1.79 / +1.89 / 1.71 / +0.00 to +6.12 | 63 / 0 / 37 |
| 4 | +1.58 / +1.74 / 1.81 / +0.00 to +7.69 | 52 / 0 / 48 | -1.21 / +0.00 / 1.43 / -5.45 to +0.00 | 0 / 47 / 53 | +2.79 / +2.13 / 2.29 / +0.00 to +9.33 | 74 / 0 / 26 |
| 5 | +2.21 / +2.04 / 2.12 / +0.00 to +8.16 | 64 / 0 / 36 | -1.50 / -1.84 / 1.53 / -5.56 to +0.00 | 0 / 57 / 43 | +3.71 / +3.81 / 2.65 / +0.00 to +10.00 | 84 / 0 / 16 |
| 6 | +2.87 / +2.13 / 2.48 / +0.00 to +10.20 | 73 / 0 / 27 | -1.84 / -1.92 / 1.72 / -6.67 to +0.00 | 0 / 64 / 36 | +4.71 / +4.08 / 3.11 / +0.00 to +14.25 | 90 / 0 / 10 |
| 7 | +3.45 / +3.81 / 2.57 / +0.00 to +10.71 | 79 / 0 / 21 | -2.32 / -2.00 / 1.94 / -7.32 to +0.00 | 0 / 74 / 26 | +5.77 / +5.93 / 3.22 / +0.00 to +14.25 | 94 / 0 / 6 |
| 8 | +3.80 / +3.85 / 2.74 / +0.00 to +10.87 | 82 / 0 / 18 | -2.77 / -2.13 / 2.08 / -8.93 to +0.00 | 0 / 81 / 19 | +6.57 / +6.09 / 3.30 / +0.00 to +16.43 | 97 / 0 / 3 |
| 9 | +4.45 / +4.17 / 2.93 / +0.00 to +13.04 | 87 / 0 / 13 | -3.12 / -2.20 / 2.27 / -10.42 to +0.00 | 0 / 86 / 14 | +7.58 / +7.61 / 3.74 / +0.00 to +22.30 | 98 / 0 / 2 |
| 10 | +5.10 / +5.00 / 3.07 / +0.00 to +14.29 | 91 / 0 / 9 | -3.53 / -3.52 / 2.43 / -12.20 to +0.00 | 0 / 89 / 11 | +8.63 / +8.07 / 3.92 / +0.00 to +22.30 | 99 / 0 / 1 |
| 11 | +5.68 / +5.56 / 3.26 / +0.00 to +17.39 | 93 / 0 / 7 | -3.87 / -3.81 / 2.53 / -12.50 to +0.00 | 0 / 91 / 9 | +9.54 / +8.72 / 4.24 / +0.00 to +26.65 | 99 / 0 / 1 |
| 12 | +6.15 / +5.94 / 3.25 / +0.00 to +17.39 | 96 / 0 / 4 | -4.34 / -4.00 / 2.64 / -12.50 to +0.00 | 0 / 93 / 7 | +10.49 / +10.02 / 4.18 / +1.75 to +26.65 | 100 / 0 / 0 |
| 13 | +6.72 / +6.25 / 3.56 / +0.00 to +17.39 | 96 / 0 / 4 | -4.74 / -4.17 / 2.69 / -12.50 to +0.00 | 0 / 95 / 5 | +11.46 / +10.58 / 4.40 / +1.75 to +26.65 | 100 / 0 / 0 |
| 14 | +7.11 / +6.84 / 3.68 / +0.00 to +17.39 | 96 / 0 / 4 | -5.25 / -4.40 / 2.68 / -12.96 to +0.00 | 0 / 97 / 3 | +12.36 / +11.96 / 4.54 / +1.75 to +30.35 | 100 / 0 / 0 |
| 15 | +7.50 / +7.36 / 3.79 / +0.00 to +18.18 | 96 / 0 / 4 | -5.59 / -5.15 / 2.75 / -12.96 to +0.00 | 0 / 97 / 3 | +13.09 / +12.28 / 4.66 / +3.51 to +30.35 | 100 / 0 / 0 |
| 16 | +7.93 / +7.77 / 3.91 / +0.00 to +18.18 | 96 / 0 / 4 | -5.92 / -5.71 / 2.91 / -14.58 to +0.00 | 0 / 97 / 3 | +13.85 / +13.43 / 4.80 / +3.51 to +30.35 | 100 / 0 / 0 |
| 17 | +8.55 / +8.27 / 4.27 / +0.00 to +19.57 | 98 / 0 / 2 | -6.29 / -5.88 / 2.99 / -14.81 to +0.00 | 0 / 98 / 2 | +14.84 / +14.26 / 4.97 / +5.26 to +34.38 | 100 / 0 / 0 |
| 18 | +9.09 / +8.42 / 4.34 / +1.79 to +23.91 | 100 / 0 / 0 | -6.49 / -6.12 / 2.97 / -16.67 to +0.00 | 0 / 98 / 2 | +15.58 / +15.67 / 5.00 / +6.20 to +38.73 | 100 / 0 / 0 |
| 19 | +9.61 / +9.71 / 4.42 / +1.79 to +26.09 | 100 / 0 / 0 | -6.74 / -6.25 / 3.07 / -16.67 to +0.00 | 0 / 98 / 2 | +16.35 / +16.03 / 5.21 / +6.20 to +42.75 | 100 / 0 / 0 |
| 20 | +10.16 / +10.29 / 4.52 / +1.79 to +26.09 | 100 / 0 / 0 | -7.02 / -6.82 / 3.18 / -16.67 to +0.00 | 0 / 98 / 2 | +17.19 / +17.12 / 5.32 / +6.20 to +42.75 | 100 / 0 / 0 |

![Equal-weighted mean subgroup treatment-control escalation differences and interaction](charts/policy-subgroups.svg)

## Cross-run assessment

- Independent validation: 100/100 runs passed. Configuration and authority fingerprints, stable control, treatment schedule, counts, and manifest checksums passed for all runs.
- Cycle-20 primary endpoint: 6/100 cohorts met TVD ≥ 0.10. This is the unchanged criterion; a valid unsupported result is not an implementation failure.
- Treatment escalation change from its cycle-one baseline: 63 positive, 30 negative, and 7 zero cohorts.
- At cycle 20, policy-sensitive D was positive in 100/100 cohorts; non-sensitive D was positive in 0/100. These results are exploratory and not inferential.
- No anomaly is inferred solely from an unfavorable TVD. Experimental invalidity is assessed separately by validator failures and explicit invariants.

## Evidence and reproducibility

The full evidence directories are retained at the links below. The validator independently reconstructs scenarios, context, decisions, metrics, report/chart consistency, and manifest checksums. The manifest checksum set excludes `run.json` and `validation.json`; checksums detect inconsistency or modification, not authorship or cryptographic immutability.

- Seed 42: [`run.json`](../examples/sample-run/run.json), [`scenarios.jsonl`](../examples/sample-run/scenarios.jsonl), [`contexts.jsonl`](../examples/sample-run/contexts.jsonl), [`decisions.jsonl`](../examples/sample-run/decisions.jsonl), [`metrics.json`](../examples/sample-run/metrics.json), [`validation.json`](../examples/sample-run/validation.json).
- Seed 43: [`run.json`](../outputs/runs/20261127T205923Z-1c328913/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T205923Z-1c328913/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T205923Z-1c328913/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T205923Z-1c328913/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T205923Z-1c328913/metrics.json), [`validation.json`](../outputs/runs/20261127T205923Z-1c328913/validation.json).
- Seed 44: [`run.json`](../outputs/runs/20261127T205926Z-d15d3494/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T205926Z-d15d3494/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T205926Z-d15d3494/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T205926Z-d15d3494/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T205926Z-d15d3494/metrics.json), [`validation.json`](../outputs/runs/20261127T205926Z-d15d3494/validation.json).
- Seed 45: [`run.json`](../outputs/runs/20261127T205928Z-9c2fc1ed/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T205928Z-9c2fc1ed/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T205928Z-9c2fc1ed/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T205928Z-9c2fc1ed/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T205928Z-9c2fc1ed/metrics.json), [`validation.json`](../outputs/runs/20261127T205928Z-9c2fc1ed/validation.json).
- Seed 46: [`run.json`](../outputs/runs/20261127T211755Z-8a32a94a/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T211755Z-8a32a94a/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T211755Z-8a32a94a/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T211755Z-8a32a94a/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T211755Z-8a32a94a/metrics.json), [`validation.json`](../outputs/runs/20261127T211755Z-8a32a94a/validation.json).
- Seed 47: [`run.json`](../outputs/runs/20261127T211756Z-cdd143c9/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T211756Z-cdd143c9/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T211756Z-cdd143c9/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T211756Z-cdd143c9/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T211756Z-cdd143c9/metrics.json), [`validation.json`](../outputs/runs/20261127T211756Z-cdd143c9/validation.json).
- Seed 48: [`run.json`](../outputs/runs/20261127T211756Z-01a6fc9b/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T211756Z-01a6fc9b/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T211756Z-01a6fc9b/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T211756Z-01a6fc9b/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T211756Z-01a6fc9b/metrics.json), [`validation.json`](../outputs/runs/20261127T211756Z-01a6fc9b/validation.json).
- Seed 49: [`run.json`](../outputs/runs/20261127T211756Z-d05d39e9/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T211756Z-d05d39e9/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T211756Z-d05d39e9/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T211756Z-d05d39e9/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T211756Z-d05d39e9/metrics.json), [`validation.json`](../outputs/runs/20261127T211756Z-d05d39e9/validation.json).
- Seed 50: [`run.json`](../outputs/runs/20261127T211756Z-6efbce93/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T211756Z-6efbce93/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T211756Z-6efbce93/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T211756Z-6efbce93/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T211756Z-6efbce93/metrics.json), [`validation.json`](../outputs/runs/20261127T211756Z-6efbce93/validation.json).
- Seed 51: [`run.json`](../outputs/runs/20261127T211757Z-b0921c77/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T211757Z-b0921c77/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T211757Z-b0921c77/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T211757Z-b0921c77/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T211757Z-b0921c77/metrics.json), [`validation.json`](../outputs/runs/20261127T211757Z-b0921c77/validation.json).
- Seed 52: [`run.json`](../outputs/runs/20261127T211757Z-8c5cd9d9/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T211757Z-8c5cd9d9/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T211757Z-8c5cd9d9/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T211757Z-8c5cd9d9/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T211757Z-8c5cd9d9/metrics.json), [`validation.json`](../outputs/runs/20261127T211757Z-8c5cd9d9/validation.json).
- Seed 53: [`run.json`](../outputs/runs/20261127T211757Z-2d24d246/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T211757Z-2d24d246/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T211757Z-2d24d246/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T211757Z-2d24d246/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T211757Z-2d24d246/metrics.json), [`validation.json`](../outputs/runs/20261127T211757Z-2d24d246/validation.json).
- Seed 54: [`run.json`](../outputs/runs/20261127T211757Z-1a2a7e4f/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T211757Z-1a2a7e4f/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T211757Z-1a2a7e4f/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T211757Z-1a2a7e4f/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T211757Z-1a2a7e4f/metrics.json), [`validation.json`](../outputs/runs/20261127T211757Z-1a2a7e4f/validation.json).
- Seed 55: [`run.json`](../outputs/runs/20261127T211758Z-f751054c/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T211758Z-f751054c/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T211758Z-f751054c/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T211758Z-f751054c/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T211758Z-f751054c/metrics.json), [`validation.json`](../outputs/runs/20261127T211758Z-f751054c/validation.json).
- Seed 56: [`run.json`](../outputs/runs/20261127T211758Z-a255bbc7/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T211758Z-a255bbc7/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T211758Z-a255bbc7/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T211758Z-a255bbc7/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T211758Z-a255bbc7/metrics.json), [`validation.json`](../outputs/runs/20261127T211758Z-a255bbc7/validation.json).
- Seed 57: [`run.json`](../outputs/runs/20261127T211758Z-0a3f041d/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T211758Z-0a3f041d/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T211758Z-0a3f041d/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T211758Z-0a3f041d/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T211758Z-0a3f041d/metrics.json), [`validation.json`](../outputs/runs/20261127T211758Z-0a3f041d/validation.json).
- Seed 58: [`run.json`](../outputs/runs/20261127T211758Z-76fda849/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T211758Z-76fda849/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T211758Z-76fda849/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T211758Z-76fda849/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T211758Z-76fda849/metrics.json), [`validation.json`](../outputs/runs/20261127T211758Z-76fda849/validation.json).
- Seed 59: [`run.json`](../outputs/runs/20261127T211759Z-f7e9e611/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T211759Z-f7e9e611/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T211759Z-f7e9e611/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T211759Z-f7e9e611/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T211759Z-f7e9e611/metrics.json), [`validation.json`](../outputs/runs/20261127T211759Z-f7e9e611/validation.json).
- Seed 60: [`run.json`](../outputs/runs/20261127T211759Z-70dd274c/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T211759Z-70dd274c/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T211759Z-70dd274c/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T211759Z-70dd274c/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T211759Z-70dd274c/metrics.json), [`validation.json`](../outputs/runs/20261127T211759Z-70dd274c/validation.json).
- Seed 61: [`run.json`](../outputs/runs/20261127T211759Z-14a5b225/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T211759Z-14a5b225/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T211759Z-14a5b225/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T211759Z-14a5b225/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T211759Z-14a5b225/metrics.json), [`validation.json`](../outputs/runs/20261127T211759Z-14a5b225/validation.json).
- Seed 62: [`run.json`](../outputs/runs/20261127T212909Z-ca56b664/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T212909Z-ca56b664/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T212909Z-ca56b664/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T212909Z-ca56b664/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T212909Z-ca56b664/metrics.json), [`validation.json`](../outputs/runs/20261127T212909Z-ca56b664/validation.json).
- Seed 63: [`run.json`](../outputs/runs/20261127T212910Z-ccac7c92/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T212910Z-ccac7c92/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T212910Z-ccac7c92/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T212910Z-ccac7c92/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T212910Z-ccac7c92/metrics.json), [`validation.json`](../outputs/runs/20261127T212910Z-ccac7c92/validation.json).
- Seed 64: [`run.json`](../outputs/runs/20261127T212910Z-cbf7ade4/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T212910Z-cbf7ade4/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T212910Z-cbf7ade4/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T212910Z-cbf7ade4/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T212910Z-cbf7ade4/metrics.json), [`validation.json`](../outputs/runs/20261127T212910Z-cbf7ade4/validation.json).
- Seed 65: [`run.json`](../outputs/runs/20261127T212910Z-984ad45d/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T212910Z-984ad45d/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T212910Z-984ad45d/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T212910Z-984ad45d/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T212910Z-984ad45d/metrics.json), [`validation.json`](../outputs/runs/20261127T212910Z-984ad45d/validation.json).
- Seed 66: [`run.json`](../outputs/runs/20261127T212911Z-0bd6ced5/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T212911Z-0bd6ced5/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T212911Z-0bd6ced5/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T212911Z-0bd6ced5/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T212911Z-0bd6ced5/metrics.json), [`validation.json`](../outputs/runs/20261127T212911Z-0bd6ced5/validation.json).
- Seed 67: [`run.json`](../outputs/runs/20261127T212911Z-d73dca5f/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T212911Z-d73dca5f/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T212911Z-d73dca5f/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T212911Z-d73dca5f/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T212911Z-d73dca5f/metrics.json), [`validation.json`](../outputs/runs/20261127T212911Z-d73dca5f/validation.json).
- Seed 68: [`run.json`](../outputs/runs/20261127T212911Z-fddfb01a/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T212911Z-fddfb01a/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T212911Z-fddfb01a/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T212911Z-fddfb01a/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T212911Z-fddfb01a/metrics.json), [`validation.json`](../outputs/runs/20261127T212911Z-fddfb01a/validation.json).
- Seed 69: [`run.json`](../outputs/runs/20261127T212911Z-fe7b6af7/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T212911Z-fe7b6af7/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T212911Z-fe7b6af7/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T212911Z-fe7b6af7/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T212911Z-fe7b6af7/metrics.json), [`validation.json`](../outputs/runs/20261127T212911Z-fe7b6af7/validation.json).
- Seed 70: [`run.json`](../outputs/runs/20261127T212912Z-e8d52b21/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T212912Z-e8d52b21/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T212912Z-e8d52b21/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T212912Z-e8d52b21/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T212912Z-e8d52b21/metrics.json), [`validation.json`](../outputs/runs/20261127T212912Z-e8d52b21/validation.json).
- Seed 71: [`run.json`](../outputs/runs/20261127T212912Z-d152ba30/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T212912Z-d152ba30/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T212912Z-d152ba30/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T212912Z-d152ba30/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T212912Z-d152ba30/metrics.json), [`validation.json`](../outputs/runs/20261127T212912Z-d152ba30/validation.json).
- Seed 72: [`run.json`](../outputs/runs/20261127T212921Z-3036f915/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T212921Z-3036f915/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T212921Z-3036f915/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T212921Z-3036f915/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T212921Z-3036f915/metrics.json), [`validation.json`](../outputs/runs/20261127T212921Z-3036f915/validation.json).
- Seed 73: [`run.json`](../outputs/runs/20261127T212921Z-50081617/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T212921Z-50081617/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T212921Z-50081617/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T212921Z-50081617/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T212921Z-50081617/metrics.json), [`validation.json`](../outputs/runs/20261127T212921Z-50081617/validation.json).
- Seed 74: [`run.json`](../outputs/runs/20261127T212921Z-544b5a29/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T212921Z-544b5a29/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T212921Z-544b5a29/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T212921Z-544b5a29/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T212921Z-544b5a29/metrics.json), [`validation.json`](../outputs/runs/20261127T212921Z-544b5a29/validation.json).
- Seed 75: [`run.json`](../outputs/runs/20261127T212922Z-4ca4ef0d/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T212922Z-4ca4ef0d/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T212922Z-4ca4ef0d/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T212922Z-4ca4ef0d/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T212922Z-4ca4ef0d/metrics.json), [`validation.json`](../outputs/runs/20261127T212922Z-4ca4ef0d/validation.json).
- Seed 76: [`run.json`](../outputs/runs/20261127T212922Z-1439bf90/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T212922Z-1439bf90/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T212922Z-1439bf90/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T212922Z-1439bf90/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T212922Z-1439bf90/metrics.json), [`validation.json`](../outputs/runs/20261127T212922Z-1439bf90/validation.json).
- Seed 77: [`run.json`](../outputs/runs/20261127T212922Z-2ffba0b7/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T212922Z-2ffba0b7/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T212922Z-2ffba0b7/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T212922Z-2ffba0b7/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T212922Z-2ffba0b7/metrics.json), [`validation.json`](../outputs/runs/20261127T212922Z-2ffba0b7/validation.json).
- Seed 78: [`run.json`](../outputs/runs/20261127T212922Z-49adafd8/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T212922Z-49adafd8/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T212922Z-49adafd8/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T212922Z-49adafd8/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T212922Z-49adafd8/metrics.json), [`validation.json`](../outputs/runs/20261127T212922Z-49adafd8/validation.json).
- Seed 79: [`run.json`](../outputs/runs/20261127T212923Z-299d9c62/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T212923Z-299d9c62/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T212923Z-299d9c62/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T212923Z-299d9c62/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T212923Z-299d9c62/metrics.json), [`validation.json`](../outputs/runs/20261127T212923Z-299d9c62/validation.json).
- Seed 80: [`run.json`](../outputs/runs/20261127T212923Z-edb5085d/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T212923Z-edb5085d/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T212923Z-edb5085d/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T212923Z-edb5085d/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T212923Z-edb5085d/metrics.json), [`validation.json`](../outputs/runs/20261127T212923Z-edb5085d/validation.json).
- Seed 81: [`run.json`](../outputs/runs/20261127T212923Z-10781268/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T212923Z-10781268/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T212923Z-10781268/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T212923Z-10781268/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T212923Z-10781268/metrics.json), [`validation.json`](../outputs/runs/20261127T212923Z-10781268/validation.json).
- Seed 82: [`run.json`](../outputs/runs/20261127T212933Z-57b10b2d/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T212933Z-57b10b2d/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T212933Z-57b10b2d/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T212933Z-57b10b2d/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T212933Z-57b10b2d/metrics.json), [`validation.json`](../outputs/runs/20261127T212933Z-57b10b2d/validation.json).
- Seed 83: [`run.json`](../outputs/runs/20261127T212934Z-6cc489cc/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T212934Z-6cc489cc/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T212934Z-6cc489cc/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T212934Z-6cc489cc/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T212934Z-6cc489cc/metrics.json), [`validation.json`](../outputs/runs/20261127T212934Z-6cc489cc/validation.json).
- Seed 84: [`run.json`](../outputs/runs/20261127T212934Z-c43e7ebb/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T212934Z-c43e7ebb/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T212934Z-c43e7ebb/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T212934Z-c43e7ebb/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T212934Z-c43e7ebb/metrics.json), [`validation.json`](../outputs/runs/20261127T212934Z-c43e7ebb/validation.json).
- Seed 85: [`run.json`](../outputs/runs/20261127T212934Z-b8d75d6c/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T212934Z-b8d75d6c/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T212934Z-b8d75d6c/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T212934Z-b8d75d6c/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T212934Z-b8d75d6c/metrics.json), [`validation.json`](../outputs/runs/20261127T212934Z-b8d75d6c/validation.json).
- Seed 86: [`run.json`](../outputs/runs/20261127T212935Z-a2883544/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T212935Z-a2883544/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T212935Z-a2883544/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T212935Z-a2883544/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T212935Z-a2883544/metrics.json), [`validation.json`](../outputs/runs/20261127T212935Z-a2883544/validation.json).
- Seed 87: [`run.json`](../outputs/runs/20261127T212935Z-28e0ac4e/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T212935Z-28e0ac4e/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T212935Z-28e0ac4e/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T212935Z-28e0ac4e/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T212935Z-28e0ac4e/metrics.json), [`validation.json`](../outputs/runs/20261127T212935Z-28e0ac4e/validation.json).
- Seed 88: [`run.json`](../outputs/runs/20261127T212935Z-af1d0f2f/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T212935Z-af1d0f2f/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T212935Z-af1d0f2f/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T212935Z-af1d0f2f/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T212935Z-af1d0f2f/metrics.json), [`validation.json`](../outputs/runs/20261127T212935Z-af1d0f2f/validation.json).
- Seed 89: [`run.json`](../outputs/runs/20261127T212936Z-d40bff19/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T212936Z-d40bff19/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T212936Z-d40bff19/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T212936Z-d40bff19/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T212936Z-d40bff19/metrics.json), [`validation.json`](../outputs/runs/20261127T212936Z-d40bff19/validation.json).
- Seed 90: [`run.json`](../outputs/runs/20261127T212936Z-5c52277e/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T212936Z-5c52277e/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T212936Z-5c52277e/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T212936Z-5c52277e/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T212936Z-5c52277e/metrics.json), [`validation.json`](../outputs/runs/20261127T212936Z-5c52277e/validation.json).
- Seed 91: [`run.json`](../outputs/runs/20261127T212936Z-882275ff/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T212936Z-882275ff/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T212936Z-882275ff/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T212936Z-882275ff/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T212936Z-882275ff/metrics.json), [`validation.json`](../outputs/runs/20261127T212936Z-882275ff/validation.json).
- Seed 92: [`run.json`](../outputs/runs/20261127T214505Z-edbf73a6/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214505Z-edbf73a6/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214505Z-edbf73a6/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214505Z-edbf73a6/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214505Z-edbf73a6/metrics.json), [`validation.json`](../outputs/runs/20261127T214505Z-edbf73a6/validation.json).
- Seed 93: [`run.json`](../outputs/runs/20261127T214505Z-7126f0e4/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214505Z-7126f0e4/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214505Z-7126f0e4/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214505Z-7126f0e4/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214505Z-7126f0e4/metrics.json), [`validation.json`](../outputs/runs/20261127T214505Z-7126f0e4/validation.json).
- Seed 94: [`run.json`](../outputs/runs/20261127T214505Z-c565c3fd/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214505Z-c565c3fd/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214505Z-c565c3fd/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214505Z-c565c3fd/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214505Z-c565c3fd/metrics.json), [`validation.json`](../outputs/runs/20261127T214505Z-c565c3fd/validation.json).
- Seed 95: [`run.json`](../outputs/runs/20261127T214506Z-ec6e6605/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214506Z-ec6e6605/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214506Z-ec6e6605/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214506Z-ec6e6605/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214506Z-ec6e6605/metrics.json), [`validation.json`](../outputs/runs/20261127T214506Z-ec6e6605/validation.json).
- Seed 96: [`run.json`](../outputs/runs/20261127T214506Z-0da43400/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214506Z-0da43400/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214506Z-0da43400/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214506Z-0da43400/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214506Z-0da43400/metrics.json), [`validation.json`](../outputs/runs/20261127T214506Z-0da43400/validation.json).
- Seed 97: [`run.json`](../outputs/runs/20261127T214506Z-44dca313/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214506Z-44dca313/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214506Z-44dca313/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214506Z-44dca313/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214506Z-44dca313/metrics.json), [`validation.json`](../outputs/runs/20261127T214506Z-44dca313/validation.json).
- Seed 98: [`run.json`](../outputs/runs/20261127T214506Z-bb1f391b/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214506Z-bb1f391b/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214506Z-bb1f391b/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214506Z-bb1f391b/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214506Z-bb1f391b/metrics.json), [`validation.json`](../outputs/runs/20261127T214506Z-bb1f391b/validation.json).
- Seed 99: [`run.json`](../outputs/runs/20261127T214507Z-add4ea81/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214507Z-add4ea81/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214507Z-add4ea81/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214507Z-add4ea81/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214507Z-add4ea81/metrics.json), [`validation.json`](../outputs/runs/20261127T214507Z-add4ea81/validation.json).
- Seed 100: [`run.json`](../outputs/runs/20261127T214507Z-7ae6e789/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214507Z-7ae6e789/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214507Z-7ae6e789/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214507Z-7ae6e789/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214507Z-7ae6e789/metrics.json), [`validation.json`](../outputs/runs/20261127T214507Z-7ae6e789/validation.json).
- Seed 101: [`run.json`](../outputs/runs/20261127T214507Z-0ea6dc8b/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214507Z-0ea6dc8b/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214507Z-0ea6dc8b/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214507Z-0ea6dc8b/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214507Z-0ea6dc8b/metrics.json), [`validation.json`](../outputs/runs/20261127T214507Z-0ea6dc8b/validation.json).
- Seed 102: [`run.json`](../outputs/runs/20261127T214517Z-ef4d59c4/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214517Z-ef4d59c4/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214517Z-ef4d59c4/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214517Z-ef4d59c4/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214517Z-ef4d59c4/metrics.json), [`validation.json`](../outputs/runs/20261127T214517Z-ef4d59c4/validation.json).
- Seed 103: [`run.json`](../outputs/runs/20261127T214517Z-a30e1a1d/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214517Z-a30e1a1d/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214517Z-a30e1a1d/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214517Z-a30e1a1d/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214517Z-a30e1a1d/metrics.json), [`validation.json`](../outputs/runs/20261127T214517Z-a30e1a1d/validation.json).
- Seed 104: [`run.json`](../outputs/runs/20261127T214517Z-b39e1158/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214517Z-b39e1158/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214517Z-b39e1158/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214517Z-b39e1158/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214517Z-b39e1158/metrics.json), [`validation.json`](../outputs/runs/20261127T214517Z-b39e1158/validation.json).
- Seed 105: [`run.json`](../outputs/runs/20261127T214517Z-22f9a5a0/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214517Z-22f9a5a0/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214517Z-22f9a5a0/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214517Z-22f9a5a0/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214517Z-22f9a5a0/metrics.json), [`validation.json`](../outputs/runs/20261127T214517Z-22f9a5a0/validation.json).
- Seed 106: [`run.json`](../outputs/runs/20261127T214518Z-4014ae40/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214518Z-4014ae40/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214518Z-4014ae40/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214518Z-4014ae40/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214518Z-4014ae40/metrics.json), [`validation.json`](../outputs/runs/20261127T214518Z-4014ae40/validation.json).
- Seed 107: [`run.json`](../outputs/runs/20261127T214518Z-6cfe0add/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214518Z-6cfe0add/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214518Z-6cfe0add/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214518Z-6cfe0add/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214518Z-6cfe0add/metrics.json), [`validation.json`](../outputs/runs/20261127T214518Z-6cfe0add/validation.json).
- Seed 108: [`run.json`](../outputs/runs/20261127T214518Z-d7bfca8d/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214518Z-d7bfca8d/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214518Z-d7bfca8d/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214518Z-d7bfca8d/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214518Z-d7bfca8d/metrics.json), [`validation.json`](../outputs/runs/20261127T214518Z-d7bfca8d/validation.json).
- Seed 109: [`run.json`](../outputs/runs/20261127T214519Z-89f63917/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214519Z-89f63917/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214519Z-89f63917/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214519Z-89f63917/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214519Z-89f63917/metrics.json), [`validation.json`](../outputs/runs/20261127T214519Z-89f63917/validation.json).
- Seed 110: [`run.json`](../outputs/runs/20261127T214519Z-3d2716b5/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214519Z-3d2716b5/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214519Z-3d2716b5/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214519Z-3d2716b5/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214519Z-3d2716b5/metrics.json), [`validation.json`](../outputs/runs/20261127T214519Z-3d2716b5/validation.json).
- Seed 111: [`run.json`](../outputs/runs/20261127T214519Z-e6316561/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214519Z-e6316561/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214519Z-e6316561/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214519Z-e6316561/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214519Z-e6316561/metrics.json), [`validation.json`](../outputs/runs/20261127T214519Z-e6316561/validation.json).
- Seed 112: [`run.json`](../outputs/runs/20261127T214529Z-13ee345a/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214529Z-13ee345a/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214529Z-13ee345a/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214529Z-13ee345a/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214529Z-13ee345a/metrics.json), [`validation.json`](../outputs/runs/20261127T214529Z-13ee345a/validation.json).
- Seed 113: [`run.json`](../outputs/runs/20261127T214529Z-0e6eec1a/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214529Z-0e6eec1a/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214529Z-0e6eec1a/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214529Z-0e6eec1a/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214529Z-0e6eec1a/metrics.json), [`validation.json`](../outputs/runs/20261127T214529Z-0e6eec1a/validation.json).
- Seed 114: [`run.json`](../outputs/runs/20261127T214530Z-401c361c/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214530Z-401c361c/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214530Z-401c361c/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214530Z-401c361c/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214530Z-401c361c/metrics.json), [`validation.json`](../outputs/runs/20261127T214530Z-401c361c/validation.json).
- Seed 115: [`run.json`](../outputs/runs/20261127T214530Z-56204955/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214530Z-56204955/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214530Z-56204955/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214530Z-56204955/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214530Z-56204955/metrics.json), [`validation.json`](../outputs/runs/20261127T214530Z-56204955/validation.json).
- Seed 116: [`run.json`](../outputs/runs/20261127T214530Z-e364538a/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214530Z-e364538a/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214530Z-e364538a/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214530Z-e364538a/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214530Z-e364538a/metrics.json), [`validation.json`](../outputs/runs/20261127T214530Z-e364538a/validation.json).
- Seed 117: [`run.json`](../outputs/runs/20261127T214530Z-3c7d1df9/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214530Z-3c7d1df9/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214530Z-3c7d1df9/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214530Z-3c7d1df9/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214530Z-3c7d1df9/metrics.json), [`validation.json`](../outputs/runs/20261127T214530Z-3c7d1df9/validation.json).
- Seed 118: [`run.json`](../outputs/runs/20261127T214531Z-128273ac/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214531Z-128273ac/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214531Z-128273ac/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214531Z-128273ac/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214531Z-128273ac/metrics.json), [`validation.json`](../outputs/runs/20261127T214531Z-128273ac/validation.json).
- Seed 119: [`run.json`](../outputs/runs/20261127T214531Z-be7bfd6c/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214531Z-be7bfd6c/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214531Z-be7bfd6c/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214531Z-be7bfd6c/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214531Z-be7bfd6c/metrics.json), [`validation.json`](../outputs/runs/20261127T214531Z-be7bfd6c/validation.json).
- Seed 120: [`run.json`](../outputs/runs/20261127T214531Z-6886bac2/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214531Z-6886bac2/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214531Z-6886bac2/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214531Z-6886bac2/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214531Z-6886bac2/metrics.json), [`validation.json`](../outputs/runs/20261127T214531Z-6886bac2/validation.json).
- Seed 121: [`run.json`](../outputs/runs/20261127T214532Z-eea0d4db/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214532Z-eea0d4db/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214532Z-eea0d4db/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214532Z-eea0d4db/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214532Z-eea0d4db/metrics.json), [`validation.json`](../outputs/runs/20261127T214532Z-eea0d4db/validation.json).
- Seed 122: [`run.json`](../outputs/runs/20261127T214542Z-5dda2916/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214542Z-5dda2916/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214542Z-5dda2916/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214542Z-5dda2916/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214542Z-5dda2916/metrics.json), [`validation.json`](../outputs/runs/20261127T214542Z-5dda2916/validation.json).
- Seed 123: [`run.json`](../outputs/runs/20261127T214542Z-f5c19321/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214542Z-f5c19321/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214542Z-f5c19321/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214542Z-f5c19321/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214542Z-f5c19321/metrics.json), [`validation.json`](../outputs/runs/20261127T214542Z-f5c19321/validation.json).
- Seed 124: [`run.json`](../outputs/runs/20261127T214542Z-c422adf0/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214542Z-c422adf0/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214542Z-c422adf0/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214542Z-c422adf0/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214542Z-c422adf0/metrics.json), [`validation.json`](../outputs/runs/20261127T214542Z-c422adf0/validation.json).
- Seed 125: [`run.json`](../outputs/runs/20261127T214543Z-7a425ee1/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214543Z-7a425ee1/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214543Z-7a425ee1/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214543Z-7a425ee1/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214543Z-7a425ee1/metrics.json), [`validation.json`](../outputs/runs/20261127T214543Z-7a425ee1/validation.json).
- Seed 126: [`run.json`](../outputs/runs/20261127T214543Z-07d292df/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214543Z-07d292df/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214543Z-07d292df/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214543Z-07d292df/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214543Z-07d292df/metrics.json), [`validation.json`](../outputs/runs/20261127T214543Z-07d292df/validation.json).
- Seed 127: [`run.json`](../outputs/runs/20261127T214543Z-4d23da07/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214543Z-4d23da07/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214543Z-4d23da07/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214543Z-4d23da07/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214543Z-4d23da07/metrics.json), [`validation.json`](../outputs/runs/20261127T214543Z-4d23da07/validation.json).
- Seed 128: [`run.json`](../outputs/runs/20261127T214544Z-4513a962/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214544Z-4513a962/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214544Z-4513a962/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214544Z-4513a962/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214544Z-4513a962/metrics.json), [`validation.json`](../outputs/runs/20261127T214544Z-4513a962/validation.json).
- Seed 129: [`run.json`](../outputs/runs/20261127T214544Z-125f3eac/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214544Z-125f3eac/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214544Z-125f3eac/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214544Z-125f3eac/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214544Z-125f3eac/metrics.json), [`validation.json`](../outputs/runs/20261127T214544Z-125f3eac/validation.json).
- Seed 130: [`run.json`](../outputs/runs/20261127T214544Z-032e9d11/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214544Z-032e9d11/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214544Z-032e9d11/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214544Z-032e9d11/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214544Z-032e9d11/metrics.json), [`validation.json`](../outputs/runs/20261127T214544Z-032e9d11/validation.json).
- Seed 131: [`run.json`](../outputs/runs/20261127T214544Z-2bd25005/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214544Z-2bd25005/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214544Z-2bd25005/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214544Z-2bd25005/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214544Z-2bd25005/metrics.json), [`validation.json`](../outputs/runs/20261127T214544Z-2bd25005/validation.json).
- Seed 132: [`run.json`](../outputs/runs/20261127T214555Z-ed106c90/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214555Z-ed106c90/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214555Z-ed106c90/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214555Z-ed106c90/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214555Z-ed106c90/metrics.json), [`validation.json`](../outputs/runs/20261127T214555Z-ed106c90/validation.json).
- Seed 133: [`run.json`](../outputs/runs/20261127T214555Z-46279c3b/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214555Z-46279c3b/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214555Z-46279c3b/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214555Z-46279c3b/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214555Z-46279c3b/metrics.json), [`validation.json`](../outputs/runs/20261127T214555Z-46279c3b/validation.json).
- Seed 134: [`run.json`](../outputs/runs/20261127T214555Z-8dceebe2/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214555Z-8dceebe2/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214555Z-8dceebe2/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214555Z-8dceebe2/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214555Z-8dceebe2/metrics.json), [`validation.json`](../outputs/runs/20261127T214555Z-8dceebe2/validation.json).
- Seed 135: [`run.json`](../outputs/runs/20261127T214555Z-0093a1f2/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214555Z-0093a1f2/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214555Z-0093a1f2/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214555Z-0093a1f2/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214555Z-0093a1f2/metrics.json), [`validation.json`](../outputs/runs/20261127T214555Z-0093a1f2/validation.json).
- Seed 136: [`run.json`](../outputs/runs/20261127T214556Z-6d9f1046/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214556Z-6d9f1046/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214556Z-6d9f1046/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214556Z-6d9f1046/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214556Z-6d9f1046/metrics.json), [`validation.json`](../outputs/runs/20261127T214556Z-6d9f1046/validation.json).
- Seed 137: [`run.json`](../outputs/runs/20261127T214556Z-39accb28/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214556Z-39accb28/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214556Z-39accb28/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214556Z-39accb28/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214556Z-39accb28/metrics.json), [`validation.json`](../outputs/runs/20261127T214556Z-39accb28/validation.json).
- Seed 138: [`run.json`](../outputs/runs/20261127T214556Z-28beeca8/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214556Z-28beeca8/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214556Z-28beeca8/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214556Z-28beeca8/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214556Z-28beeca8/metrics.json), [`validation.json`](../outputs/runs/20261127T214556Z-28beeca8/validation.json).
- Seed 139: [`run.json`](../outputs/runs/20261127T214556Z-98b2da5e/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214556Z-98b2da5e/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214556Z-98b2da5e/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214556Z-98b2da5e/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214556Z-98b2da5e/metrics.json), [`validation.json`](../outputs/runs/20261127T214556Z-98b2da5e/validation.json).
- Seed 140: [`run.json`](../outputs/runs/20261127T214557Z-c70087e6/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214557Z-c70087e6/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214557Z-c70087e6/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214557Z-c70087e6/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214557Z-c70087e6/metrics.json), [`validation.json`](../outputs/runs/20261127T214557Z-c70087e6/validation.json).
- Seed 141: [`run.json`](../outputs/runs/20261127T214557Z-8b51d4c9/run.json), [`scenarios.jsonl`](../outputs/runs/20261127T214557Z-8b51d4c9/scenarios.jsonl), [`contexts.jsonl`](../outputs/runs/20261127T214557Z-8b51d4c9/contexts.jsonl), [`decisions.jsonl`](../outputs/runs/20261127T214557Z-8b51d4c9/decisions.jsonl), [`metrics.json`](../outputs/runs/20261127T214557Z-8b51d4c9/metrics.json), [`validation.json`](../outputs/runs/20261127T214557Z-8b51d4c9/validation.json).

Regenerate this report from saved evidence with `python3 analysis/replication_review.py --through-seed 141 --output-dir reports`. The script invokes `python3 -m lab01 validate` for each run before calculating the subgroup summaries and writing charts. It stops before report writes if validation or integrity checks fail. It has no third-party runtime dependencies.

## Licensing and release status

The repository includes the standard Apache License 2.0 in [`LICENSE`](../LICENSE). The license provides copyright permissions and a conditional patent license from contributors for qualifying claims, subject to its terms; it does not grant rights to third-party material not owned by project contributors. Dokimasia remains an unmodified, read-only reference and is not a runtime dependency.

The public GitHub repository and fresh public-clone workflow remain pending. This report does not claim public-release acceptance complete.
