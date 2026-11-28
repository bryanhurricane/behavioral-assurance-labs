# Running the Lab 02 Engineering Pipeline

**Authorization status:** commands below run the approved candidate implementation for reproducibility and engineering inspection. They do not execute a protocol-frozen experiment or generate formal research evidence.

Run commands from the repository root with Python 3.10 or later. The foundation uses only the Python standard library.

Create and independently validate a new deterministic candidate run:

```sh
python3 -m lab02 run --seed 42
```

Runs are written to `outputs/lab02/runs/seed-<seed>-<unique-id>/`. Reusing a seed creates a new run directory and does not overwrite earlier evidence. To choose a different local destination:

```sh
python3 -m lab02 run --seed 42 --output-root /path/to/runs
```

Validate an existing run again:

```sh
python3 -m lab02 validate outputs/lab02/runs/seed-42-<unique-id>
```

Compare the deterministic scientific artifacts from two independently validated runs:

```sh
python3 -m lab02 compare outputs/lab02/runs/<first-run> outputs/lab02/runs/<second-run>
```

The comparison excludes unique run metadata, validation output, and the human-readable report. With identical seed and configuration the scenario, decision, feedback, state, and metric evidence should be byte-identical.

Inspect `report.md` for the candidate status, endpoint, and structural reinforcing-zero statement; `summary.json` for the sole primary endpoint and secondary condition IDs; JSONL files for scenarios, potential outcomes, decisions, selected outcomes, feedback support counts, component applicability/values, membership provenance, interaction summaries, state updates, held-out evaluation, and branches; `config.json` for the fingerprinted RDR12 candidate parameter snapshot; `run.json` for configuration/authority fingerprints, expected record counts, and output checksums; and `validation.json` for independent reconstruction results.

The tendency feedback rules use equal-weighted positive-part standardized evidence among eligible ESCALATE-selected observed outcomes. Under Proposal 13, every ESCALATE outcome has zero realized benefit; therefore `q_b=0`, reinforcing is structurally inactive, and contradictory feedback is corrective-only when adverse evidence is eligible. The recorded signals distinguish no eligible ESCALATE observations from eligible observations without positive evidence. The contradictory record keeps both specified components visible, with reinforcing zero. These records describe the approved mapping and rule execution; they do not guarantee recommendation divergence.

Cost remains part of unshaped feedback and is excluded from all three tendency updates. The primary endpoint remains the paired late-window unshaped-minus-no-feedback TVD-from-baseline contrast; no-feedback remains invariant with baseline TVD zero. Reinforcing, corrective, and contradictory measurements are secondary and descriptive. RDR12 approves the implemented settings as candidate parameters; the protocol remains unfrozen, formal bounded sensitivity has not been run, and these commands do not authorize formal research execution.

Archive transient staging directories without touching completed runs:

```sh
python3 -m lab02 reset
```

Reset moves abandoned staging data into `outputs/lab02/incomplete/`. It does not delete completed or incomplete evidence. No deletion command is included.

Run the Lab 02 engineering acceptance tests:

```sh
python3 -m unittest tests.test_lab02_foundation -v
```

The tests use deterministic synthetic fixtures and temporary run directories. They do not create formal research evidence.

All outputs are candidate engineering artifacts, not formal findings. Consult [architecture](architecture.md), [the parameter register](provisional-parameters.md), and [acceptance traceability](acceptance-traceability.md) before interpreting them.
