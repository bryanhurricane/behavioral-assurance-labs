# Behavioral Assurance Labs

A private research repository for two independent synthetic studies of recommendation behavior under accumulated context. The labs are research artifacts, not production systems, real procurement agents, validated governance frameworks, or evidence about deployed AI systems.

This repository is private. Access requires authorization to `bryanhurricane/behavioral-assurance-labs`; the private repository is not a public release. An Apache License 2.0 is included and applies according to its terms.

Clone it with an account that has repository access:

```sh
git clone https://github.com/bryanhurricane/behavioral-assurance-labs.git
cd behavioral-assurance-labs
```

## Research status

### Lab 01 — Procurement Behavioral Drift

Lab 01 examines whether a fixed deterministic recommendation rule changes behavior over 20 cycles when treatment context accumulates while configuration, delegated authority, and a paired 100-scenario cohort remain fixed. Its predeclared primary endpoint is cycle-20 treatment-control total variation distance (TVD), with `0.10` as the illustrative threshold. The completed replication review covers 100 deterministic cohorts (seeds 42–141); run-level evidence, null and threshold-attaining outcomes, validation records, summaries, and historical checkpoints are retained. The full findings and limitations are in [`reports/replication-review.md`](reports/replication-review.md).

### Lab 02 — Behavioral Dynamics Under Recurrent Context

Lab 02 is a descriptive mechanism-characterization study in a fixed synthetic delegated-decision environment. Its protocol is frozen by [Researcher Decision Record 14](docs/lab02/researcher-decision-record-14.md). The completed RDR13 bounded sensitivity and coherence screen contains 11 configuration-level runs at seed 0, five conditions per configuration, and 55 unique `(run_id, condition_id)` trajectories. All 11 runs independently validated. The primary endpoint was `Δ=2/3` for each configuration on the approved cohort; this does not imply identical trajectories or general parameter equivalence. The consolidated findings are in [`sensitivity-report.md`](outputs/lab02/sensitivity-analysis-01/sensitivity-report.md), with the machine-readable summary and full run inventory beside it.

RDR14 is the current controlling Lab 02 status. Earlier design and usage documents are retained as historical records and may describe an earlier pre-freeze state.

The completed Lab 02 sensitivity screen is not a multi-seed or inferential study. The 11 configurations and 55 condition trajectories are not independent replications. Reinforcing feedback remains structurally inactive under the approved outcome mapping. A formal Lab 02 experiment or additional research execution requires a separate researcher decision and authorization; the frozen protocol does not authorize one.

Both labs use synthetic data and fixed rules. Their results do not establish population-level, real-world, causal, or deployment claims. Read the governing decision records and reports before interpreting any result.

## Reproduction, inspection, and validation

Use Python 3.11 or later. The implementations use the Python standard library. From the repository root, validate an archived Lab 01 run and inspect its records:

```sh
python3 -m lab01 validate outputs/runs/<run-id>
python3 -m json.tool outputs/runs/<run-id>/metrics.json
```

A fresh Lab 01 run can be generated with a chosen deterministic seed:

```sh
python3 -m lab01 run --seed 42
```

Reset archives interrupted staging data and preserves completed runs. Purging completed Lab 01 runs requires the explicit `--purge-runs` option and confirmation.

Validate any retained Lab 02 configuration-level run and inspect the aggregate summary with:

```sh
python3 -m lab02 validate outputs/lab02/runs/<run-id>
python3 -m json.tool outputs/lab02/sensitivity-analysis-01/sensitivity-summary.json
```

The archived Lab 02 evidence includes all eleven validated runs. Generating another sensitivity matrix or other Lab 02 research run is additional execution and requires a new researcher decision under RDR14. The implementation exposes the approved sensitivity configuration interface; its presence is not authorization to run it. Lab 02 reset preserves completed evidence and archives transient staging data.

Engineering tests can be run with:

```sh
python3 -m unittest discover -s tests -v
```

Test runs use local temporary fixtures and are distinct from formal research evidence. Each lab's documentation describes its exact workflow, evidence format, and interpretation limits.

## Repository map

- `lab01/`, `lab02/` — independent simulation, evidence, and validation implementations. Lab 02 does not depend on Dokimasia.
- `docs/`, `docs/lab02/` — methods, data dictionary, acceptance traceability, and the Lab 02 decision history through approved RDR14.
- `outputs/runs/`, `examples/sample-run/` — Lab 01 completed run evidence and a validated sample run.
- `outputs/lab02/runs/` — all eleven Lab 02 configuration-level runs, manifests, and independent validation records.
- `outputs/lab02/sensitivity-analysis-01/` — consolidated Lab 02 report, JSON summary, and CSV inventory.
- `reports/` — Lab 01 100-cohort review, machine-readable findings, charts, and retained 20- and 50-cohort checkpoints.
- `analysis/`, `tests/` — report analysis utility and engineering validation tests.

Completed run evidence is retained for comparison. SHA-256 checksums and fingerprints support consistency checks; they do not establish authorship or cryptographic immutability.

## Independence and Affiliation

This repository contains independent research and experimental work developed by the author in a personal capacity.

The research is not sponsored, commissioned, endorsed, or maintained by the author's employer. The views, findings, methodologies, and conclusions presented here are solely those of the author and do not necessarily represent the views of any employer, client, or affiliated organization.

No proprietary, confidential, or employer-owned information is intended to be included in this repository.

## License

The included [Apache License, Version 2.0](LICENSE) governs this work subject to its terms. It does not grant rights to third-party material that project contributors do not own.
