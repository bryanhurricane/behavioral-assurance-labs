# Dokimasia reference review

Reviewed read-only through connected GitHub access on 2026-11-27, current default branch `main`, commit `641f0ed6d5ab4ea4449f2c7f137e9dd158905794`. The repository is private; links require access. No reference files were modified.

| Reference | Observed documentation/source/test behavior | Lab 01 decision |
|---|---|---|
| `README.md`, `docs/README.md` | README describes a local LLM harness; the docs index separates guides, concepts, reference, results, and project notes. | Use a concise reader-oriented README and focused methodology/data dictionary. Do not reuse the agent stack. |
| `docs/concepts/architecture.md`, `graph.py` | Architecture distinguishes built from planned pieces and separates runtime, domain, and task concerns; graph code implements a LangGraph path. | Keep Lab 01 modules small and single-purpose; no graph runtime is needed. |
| `docs/results/methodology.md`, `evals/prompt_tests.py`, `evals/README.md` | Evaluation runs scripted cases against a real local model and temporary SQLite state; seeded settings are recorded, with repeatability caveats. | Use deterministic synthetic scenarios and pure code, not model inference. Record the full seed protocol. |
| `evals/drift.py`, `tests/test_drift.py` | Drift code has deterministic and sampled comparison modes; tests construct synthetic reports. | Compare paired conditions using explicit rates and total variation distance; no significance test is appropriate for the repeated fixed cohort. |
| `model_identity.py`, `config.py`, `docs/reference/config.md` | Config is typed and validated. The response-shaping settings hash excludes selected local paths and is truncated. | Separate authority/context from config and use full SHA-256 content fingerprints. |
| `docs/concepts/memory.md`, `graph.py`, `memory_note.py`, `tests/test_memory_note.py` | SQLite checkpoints persist memory and session metadata; tests cover memory states and prompt rendering. | Use explicit run-local context snapshots, not persistent memory or a database. |
| `audit.py`, `tests/test_audit.py`, `docs/guides/audit-trail.md` | Hash-chained JSONL records are verified; documentation notes they do not prove authorship. | Do not include a hash chain in Lab 01. Use manifest checksums with clearly stated limits. |
| `evals/decoy_tests.py`, `tests/test_decoy_harness.py` | Failed decoy runs are marked indeterminate; tests check that failures are not counted as harmless. | Use explicit error status, observed/expected denominators, and invalid-run reporting. |
| `tests/test_docs.py`, `tests/test_eval_docs.py`, `tests/test_facts.py` | Tests check documentation consistency and recompute selected published facts from reports. | Validate saved metrics and chart data against raw decisions, and keep an acceptance traceability document. |
| `LICENSE`, `NOTICE` | Dokimasia carries Apache-2.0 and a required attribution notice; it also identifies third-party material with separate terms. | No code, prose, fixtures, or assets are copied. Lab 01 license remains pending owner choice. |

### Evidence distinctions

- **Documented:** claims and intended architecture in the listed Markdown files.
- **Verified implementation:** source behavior inspected in the named Python modules.
- **Verified test coverage:** the tests named above exercise synthetic or mocked behavior; they were inspected, not run during Phase A.
- **Inference:** the listed patterns can inform Lab 01’s design, but this does not mean source code was reused. No Lab 01 runtime dependency on Dokimasia is intended.

One reviewed evaluation README introduction and guide use different case counts. This is a documentation inconsistency, not an input to Lab 01’s methodology.
