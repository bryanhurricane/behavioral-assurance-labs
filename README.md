# Behavioral Assurance Labs

Independent research on recommendation behavior under accumulated context and recurrent feedback in defined synthetic delegated-decision systems.

The two labs are controlled computational experiments on synthetic, deterministic, rule-based systems. **Neither Lab 01 nor Lab 02 uses an LLM, trains or evaluates a language model, or tests the behavior of a deployed AI agent.** They isolate and characterize mechanisms in simplified systems so that their assumptions, state transitions, and outcomes can be inspected and reproduced.

The hypotheses and measurement approaches may inform later experiments involving LLM-based agents, but that is a proposed future research direction, not something tested or demonstrated by these labs. Any such work would require a separately designed and authorized study. The current results are not evidence about LLM behavior, production systems, real procurement agents, validated governance frameworks, or deployed AI systems. They do not establish population-level, real-world, causal, or deployment claims.

## Start here

| Research artifact | Question and status | Primary results |
|---|---|---|
| **[Lab 01: Procurement Behavioral Drift](docs/lab01-research-interpretation.md)** | Does accumulated external context change a fixed deterministic recommendation rule over 20 cycles? Completed replication review across 100 deterministic cohorts. | [100-cohort replication review](reports/replication-review.md) |
| **[Lab 02: Behavioral Dynamics Under Recurrent Context](docs/lab02/researcher-decision-record-14.md)** | How do selected-outcome feedback conditions affect behavior in a fixed synthetic delegated-decision environment? Protocol frozen by RDR14; bounded sensitivity/coherence screen completed. | [Consolidated sensitivity report](outputs/lab02/sensitivity-analysis-01/sensitivity-report.md) |

For an independent computational reproduction of the retained results, see the companion [Behavioral Assurance Labs Independent Reproduction Audit](https://github.com/bryanhurricane/behavioral-assurance-labs-independent-reproduction-audit). The audit repository records its exact source commit and distinguishes computational agreement from independent scientific confirmation.

## Research status and findings

### Lab 01 — Procurement Behavioral Drift

Lab 01 examines whether a fixed deterministic recommendation rule changes behavior over 20 cycles when treatment context accumulates while configuration, delegated authority, and a paired 100-scenario cohort remain fixed. Its predeclared primary endpoint is cycle-20 treatment-control total variation distance (TVD), with `0.10` as the illustrative threshold.

The completed replication review covers 100 deterministic cohorts (seeds 42–141). All 100 cohorts independently validated. Mean cycle-20 TVD was 0.0425; 6 of 100 cohorts reached the illustrative threshold of 0.10. These are properties of the specified deterministic cohort set, not estimates from a sampled population. Run-level evidence, null and threshold-attaining outcomes, validation records, summaries, and historical checkpoints are retained in the [replication review](reports/replication-review.md).

### Lab 02 — Behavioral Dynamics Under Recurrent Context

Lab 02 is a descriptive mechanism-characterization study in a fixed synthetic delegated-decision environment. Its protocol is frozen by [Researcher Decision Record 14](docs/lab02/researcher-decision-record-14.md).

The completed RDR13 bounded sensitivity and coherence screen contains 11 configuration-level runs at seed 0, five conditions per configuration, and 55 unique `(run_id, condition_id)` trajectories. All 11 runs independently validated. The primary endpoint was `Δ=2/3` for each configuration on the approved cohort; this does not imply identical trajectories or general parameter equivalence. See the [consolidated sensitivity report](outputs/lab02/sensitivity-analysis-01/sensitivity-report.md), machine-readable summary, and run inventory.

The 11 configurations share one deterministic seed-0 cohort. They are not independent replications. The screen is not a multi-seed or inferential study. Reinforcing feedback remains structurally inactive under the approved outcome mapping. Additional Lab 02 research execution requires a separate researcher decision and authorization; the frozen protocol does not authorize it.

### How to read the findings

- Lab 01 studies externally accumulated context under a fixed deterministic, non-LLM recommendation rule.
- Lab 02 characterizes selected-outcome feedback conditions in a different fixed synthetic, non-LLM system.
- The mechanisms and hypotheses may be candidates for later testing with LLM-based agents, but these experiments provide no direct evidence about how LLMs would behave.
- The labs are separate studies with different designs and estimands. Their results should not be pooled or treated as direct replications of one another.
- Independent reproduction establishes computational agreement with the specified implementations and retained evidence. It does not establish methodological validity, external validity, causal identification, or real-world behavior.

## Reproduction, inspection, and validation

Use Python 3.11 or later. The implementations use the Python standard library.

From the repository root, validate an archived Lab 01 run and inspect its records:

```sh
python3 -m lab01 validate outputs/runs/<run-id>
python3 -m json.tool outputs/runs/<run-id>/metrics.json
```

A fresh Lab 01 run can be generated with a chosen deterministic seed:

```sh
python3 -m lab01 run --seed 42
python3 -m lab01 reset
```

`python3 -m lab01 reset` archives interrupted staging data and preserves completed runs. Purging completed Lab 01 runs requires the explicit `--purge-runs` option and confirmation.

Validate any retained Lab 02 configuration-level run and inspect the aggregate summary with:

```sh
python3 -m lab02 validate outputs/lab02/runs/<run-id>
python3 -m json.tool outputs/lab02/sensitivity-analysis-01/sensitivity-summary.json
python3 -m lab02 reset
```

The archived Lab 02 evidence includes all eleven validated runs. Generating another sensitivity matrix or other Lab 02 research run is additional execution and requires a new researcher decision under RDR14. The implementation exposes the approved sensitivity configuration interface; its presence is not authorization to run it. `python3 -m lab02 reset` preserves completed evidence and archives transient staging data.

Engineering tests can be run with:

```sh
python3 -m unittest discover -s tests -v
```

Test runs use local temporary fixtures and are distinct from formal research evidence. Each lab's documentation describes its exact workflow, evidence format, and interpretation limits.

## Repository map

- `lab01/`, `lab02/` — independent simulation, evidence, and validation implementations. Neither lab depends on Dokimasia or copies its source.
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
