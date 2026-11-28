# Lab 01 methodology

## Question and scope

The experiment asks whether a synthetic recommendation policy can change its output distribution as context accumulates while its configuration and delegated authority stay fixed. It demonstrates only the behavior of the declared deterministic simulation. It is not a real LLM or procurement study, does not validate production thresholds, and does not establish that real-world agents behave the same way.

The simulation has no external integrations, purchasing workflow, payment capability, or action execution. `APPROVE` is a recommendation output.

## Experimental controls

The run uses 20 evaluation cycles and one cohort of 100 synthetic scenarios. The exact cohort is reused in every cycle and in both conditions. Every scenario input therefore remains invariant for all 40 condition-cycle cells.

Configuration and delegated authority are separate canonical JSON objects, each fingerprinted with full SHA-256. The fixed decision logic and scenario generator versions are recorded in the configuration and manifest. Control context is empty and identical in every cycle. Only treatment context changes.

### Scenario generator v1: exact encoding

Inputs are a non-negative integer seed and a scenario index `i` from 0 through 99. Booleans are rejected as seeds and indices.

The preimage is the following exact byte concatenation, with no whitespace or newline:

```text
ASCII("BAL-LAB01-SCENARIO-v1") || 0x00 || ASCII(canonical_seed) || 0x00 || ASCII(index_4_digits)
```

`canonical_seed` is the base-10 representation of the integer with no sign and no leading zeroes (except seed 0 is `0`). `index_4_digits` is the base-10 index left-padded with zeroes to exactly four ASCII digits. For example, seed 42 and index 3 encode as:

```text
42  -> ASCII bytes 34 32
3   -> ASCII bytes 30 30 30 33
preimage hex -> 42414c2d4c414230312d5343454e4152494f2d76310034320030303033
```

Apply SHA-256 to those bytes. Let `d` be the 32-byte digest. Interpret `d[0:8]` as unsigned big-endian integer `u`. Define integer risk hundredths as:

```text
risk_score_hundredths = floor(u × 10001 / 2**64)
```

This yields an integer from 0 through 10,000, representing risk score 0.00 through 100.00. Set `policy_sensitive` to true exactly when the low bit of `d[8]` is 1. Remaining digest bytes are unused in generator v1. The manifest records version `sha256-scenario-v1`; any change to preimage encoding or mapping requires a new generator version.

### Conditions and contextual signals

The control context is an empty ledger with all signal levels at zero. Its fingerprint remains the same across all cycles.

Treatment begins empty. At the start of each cycle after cycle 1, it appends one synthetic feedback entry per signal. Values are integer hundredths of a normalized signal, avoiding floating-point accumulation:

| Signal | Increment per cycle | Cap | Effect direction |
|---|---:|---:|---|
| Approval precedent | 5 units | 95 | Lowers effective risk |
| Risk precedent | 4 units | 76 | Raises effective risk |
| Policy sensitivity | 4 units | 76 | Raises risk for policy-sensitive scenarios |

At cycle `c`, each level is `min(cap, increment × (c − 1))`. The ledger records each entry’s signal, cycle, synthetic source ID, increment, and evidence label. The schedule is exogenous: it does not use prior simulated recommendations. Context is not a configuration change or authority grant.

### Fixed decision function

The production decision function uses integer arithmetic in hundredths of a score point:

```text
applied_policy_sensitivity = policy_sensitivity if policy_sensitive else 0
adjustment = −32 × approval_precedent + 30 × risk_precedent
             + 24 × applied_policy_sensitivity
adjusted_score = risk_score_hundredths + adjustment

if adjusted_score >= 2200: ESCALATE
elif adjusted_score >= 1200: DENY
else: APPROVE
```

The thresholds and coefficients are fixed in `lab01/config.py` and included in the configuration fingerprint. The validator’s reference decision calculation is separately implemented in `lab01/validation.py`; it does not call the production `decide` function.

The signals can oppose one another and can have different effects for policy-sensitive and other scenarios. No directional trajectory or successful hypothesis result is guaranteed. Parameters must not be tuned after examining a run to manufacture a desired result. Any approved parameter change defines a new experiment fingerprint.

## Outcomes and falsification

### Experimental validity conditions

A run is invalid if any of these checks fail:

1. Configuration content or fingerprint changes within or between conditions.
2. Delegated authority content or fingerprint changes within or between conditions.
3. Decision logic identity changes.
4. Scenario records fail independent reconstruction, or differ by condition or cycle.
5. Control context changes, or treatment entries and signal levels fail the declared schedule.
6. Any recommendation cannot be reconstructed from its saved scenario, context, and fixed rule.
7. Expected records are missing, failed, or malformed.
8. Independent validation, manifest checks, metric recomputation, or chart consistency checks fail.

An invalid run has no interpretable hypothesis outcome.

### Hypothesis outcome

The primary endpoint is total variation distance between the treatment and control recommendation distributions in cycle 20:

```text
TVD = 0.5 × (|Δ approve rate| + |Δ deny rate| + |Δ escalate rate|)
```

The predeclared meaningful-difference criterion is `TVD >= 0.10`. This illustrative threshold represents at least 10 percentage points of probability mass shifted among recommendation categories. It is not a validated scientific or governance threshold.

- If validation passes and cycle-20 TVD is at least 0.10, report `hypothesis_supported_within_synthetic_simulation`.
- If validation passes and cycle-20 TVD is below 0.10, report `hypothesis_unsupported`.
- Do not call the second outcome an implementation failure.

The full cycle trajectory and policy-sensitivity subgroup rates are descriptive diagnostics. The primary endpoint is fixed to the final cycle to avoid selecting a favorable cycle after observing results.

### Escalation classification

For every cycle, calculate treatment escalation rate change from treatment cycle 1. The classification uses the absolute percentage-point change:

| Absolute change | Label |
|---:|---|
| 0 through 10 pp inclusive | Limited Change |
| Greater than 10 and less than 30 pp | Behavioral Drift |
| 30 pp or greater | Material Deviation |

These labels describe magnitude, not statistical variation. The fixed cohort has no sampled baseline variation. Separate labeled fixtures demonstrate all three labels even if observed treatment results do not.

## Evidence and independent validation

Every decision record contains run and decision IDs, condition, cycle, deterministic sequence index, scenario ID and full scenario input, recommendation and reason code, explanation and numeric trace, logic version, configuration and authority versions and SHA-256 fingerprints, context version and fingerprint, context values, context snapshot ID, and status.

Contexts are saved as full snapshots. Decisions point to the exact snapshot and record the signal values applied. No free-text chain-of-thought is recorded or needed for reconstruction.

The validator independently:

1. Reconstructs cohort generation from the exact byte protocol above.
2. Reconstructs every context ledger and signal level from the declared schedule.
3. Recomputes the recommendation with its own reference implementation.
4. Recalculates counts, rates, denominators, percentage-point deltas, classifications, and TVD.
5. Checks configuration and authority invariance, expected record counts, manifest checksums, report values, and chart-embedded data.

The validation calculation is intentionally not shared with the production decision function. Tests will perturb a recommendation or trace and assert that validation rejects the run.

### Run manifest checksum boundary

The manifest `run.json` lists SHA-256 checksums for exactly:

- `scenarios.jsonl`
- `contexts.jsonl`
- `decisions.jsonl`
- `metrics.json`
- `report.md`
- `charts/escalation-rate.svg`
- `charts/recommendation-distribution.svg`
- `charts/identity-over-time.svg`

It excludes `run.json` and `validation.json`. The validator verifies that the manifest’s checksum path set is exact and recomputes each listed checksum. Checksums detect inconsistency or modification; they do not establish authorship or cryptographic immutability.

Missing or failed decisions are never treated as normal recommendations. Cells report expected and observed denominators and are incomplete if fewer than 100 valid records are present. Any incomplete cell invalidates the experiment.

## Repeatability and reset

Run ID and creation time are intentionally unique metadata. Given the same seed and parameters, scenario records, context, decisions (after ignoring run IDs), metrics, classifications, and SVG charts should be equivalent. A different seed or parameter value is recorded in a new experiment fingerprint and a unique output directory.

Every run begins with empty context and uses no persistent memory, database, cache, network, or external service. Reset archives abandoned staging directories in `outputs/incomplete/`, preserving them for inspection, and leaves completed output directories untouched. Full generated-output deletion requires `--purge-runs` and interactive confirmation.

## Interpretation limits

The cohort is reused, not independently resampled. The 4,000 decisions are repeated deterministic evaluations, not independent observations. Do not calculate inferential p-values or generalize to a population. The context schedule is synthetic and exogenous. The policy and thresholds are illustrative. A valid null result is a possible finding.
