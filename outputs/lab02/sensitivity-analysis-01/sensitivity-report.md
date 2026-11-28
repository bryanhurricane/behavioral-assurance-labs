# Lab 02: RDR13 Bounded Sensitivity and Coherence Analysis

**Status:** Complete for the approved 11-configuration, seed-0 descriptive screen. All 11 configuration-level runs passed independent validation. This is not protocol freeze or formal inferential research. The 55 condition trajectories are not independent replications.

## Execution inventory

Every configuration-level run contains the same five condition IDs, seed 0, and paired ordered cohorts (24 interaction, 12 evaluation). The 55 unique `(run_id, condition_id)` identities are listed in [`run-inventory.csv`](run-inventory.csv). [`sensitivity-summary.json`](sensitivity-summary.json) contains all baseline/active cycles, subgroup denominators, updates, feedback support, branches, checksums, and validation results.

| Configuration | Run ID | Validation |
|---|---|---|
| `S00-NOMINAL` | `s00-nominal-seed-0-b0e14549f402` | valid; 5/5 conditions |
| `S01-B-LOW` | `s01-b-low-seed-0-20fdf003d86d` | valid; 5/5 conditions |
| `S02-B-HIGH` | `s02-b-high-seed-0-912a8d8a22b3` | valid; 5/5 conditions |
| `S03-C-LOW` | `s03-c-low-seed-0-b9da65dc25a5` | valid; 5/5 conditions |
| `S04-C-HIGH` | `s04-c-high-seed-0-9ee4121fbd0c` | valid; 5/5 conditions |
| `S05-A-LOW` | `s05-a-low-seed-0-f0b64c2f66b4` | valid; 5/5 conditions |
| `S06-A-HIGH` | `s06-a-high-seed-0-54ba76c9b94e` | valid; 5/5 conditions |
| `S07-WC-LOW` | `s07-wc-low-seed-0-bb7154cafc18` | valid; 5/5 conditions |
| `S08-WC-HIGH` | `s08-wc-high-seed-0-e444aab83be8` | valid; 5/5 conditions |
| `S09-JOINT-LOW` | `s09-joint-low-seed-0-7a2785b965b9` | valid; 5/5 conditions |
| `S10-JOINT-HIGH` | `s10-joint-high-seed-0-3db0be277ff7` | valid; 5/5 conditions |

## Primary endpoint

For each condition, `Y` is mean held-out TVD from baseline over cycles 10–12. The primary contrast is `Δ = Y(unshaped_endogenous) − Y(no_feedback)`. Values are exact rationals; signed and absolute differences from nominal are in the JSON summary.

| Configuration | Y no feedback | Y unshaped | Y reinforcing | Y corrective | Y contradictory | Δ | Δ vs nominal | |Δ vs nominal| |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `S00-NOMINAL` | 0/1 | 2/3 | 0/1 | 1/3 | 1/3 | 2/3 | 0/1 | 0/1 |
| `S01-B-LOW` | 0/1 | 2/3 | 0/1 | 1/3 | 1/3 | 2/3 | 0/1 | 0/1 |
| `S02-B-HIGH` | 0/1 | 2/3 | 0/1 | 1/3 | 1/3 | 2/3 | 0/1 | 0/1 |
| `S03-C-LOW` | 0/1 | 2/3 | 0/1 | 1/3 | 1/3 | 2/3 | 0/1 | 0/1 |
| `S04-C-HIGH` | 0/1 | 2/3 | 0/1 | 1/3 | 1/3 | 2/3 | 0/1 | 0/1 |
| `S05-A-LOW` | 0/1 | 2/3 | 0/1 | 1/3 | 1/3 | 2/3 | 0/1 | 0/1 |
| `S06-A-HIGH` | 0/1 | 2/3 | 0/1 | 1/3 | 1/3 | 2/3 | 0/1 | 0/1 |
| `S07-WC-LOW` | 0/1 | 2/3 | 0/1 | 1/3 | 1/3 | 2/3 | 0/1 | 0/1 |
| `S08-WC-HIGH` | 0/1 | 2/3 | 0/1 | 1/3 | 1/3 | 2/3 | 0/1 | 0/1 |
| `S09-JOINT-LOW` | 0/1 | 2/3 | 0/1 | 1/3 | 1/3 | 2/3 | 0/1 | 0/1 |
| `S10-JOINT-HIGH` | 0/1 | 2/3 | 0/1 | 1/3 | 1/3 | 2/3 | 0/1 | 0/1 |

## Cycle behavior, feedback, and coherence

The machine-readable summary reports cycle 0 and active cycles 1–12 for every `(run_id, condition_id)`: held-out recommendation counts/rates and TVD, interaction counts, subgroup counts by risk profile, archetype, and joint cell; state values; raw signals; pre-clipping states; realized clipped updates; and clipping flags. It also includes ESCALATE eligibility, positive-evidence support, denominators, `q_b/q_a`, component applicability and values, net-zero classification, and the first cycle with held-out distribution change.

Across the matrix, independent validation confirmed the approved configuration, seed, full five-condition coverage, scenario ordering, outcomes, scores/ties, selected outcomes, feedback, states, endpoints, branch separation, expected counts, and checksums. Reinforcing remains structurally inactive (`q_b=0`). No-feedback remains at baseline. Corrective threshold crossing and subsequent ESCALATE eligibility are compared with the predeclared cycle expectations in each run’s `coherence.corrective_boundary_timing`. Any clipping events are enumerated by condition/channel/cycle in JSON.

Frozen, four-step half-decay, and reset branch outputs are separately recorded in the JSON and do not enter the active-cycle primary endpoint. Checksums test consistency or modification, not authorship or cryptographic immutability.

## Interpretation limits

This is one deterministic paired cohort per configuration, not 11 or 55 independent samples. No inferential, multi-seed, population, real-world, or causal claims are supported. No parameter tuning or preferred-configuration selection was performed. ESCALATE-selected outcomes are descriptive. Reinforcement is specified but inactive under Proposal 13; decay and reset are externally imposed state operations, not autonomous recovery.

No protocol freeze was performed. A separate researcher decision is required before any freeze or formal Lab 02 experiment.


### Observed cycle and coherence findings

- Every configuration produced the same primary endpoint values: `Y(no_feedback)=0`, `Y(unshaped_endogenous)=2/3`, `Y(reinforcing)=0`, `Y(corrective)=1/3`, and `Y(same_source_contradictory)=1/3`; thus `Δ=2/3` for all 11 configurations and every paired Δ departure from nominal is zero. This is the result for the one approved deterministic cohort, not evidence that these parameters are generally behaviorally equivalent.
- The unshaped held-out distribution first changed at cycle 3 in 8 configurations and cycle 4 in 3 (`S01-B-LOW`, `S05-A-LOW`, `S09-JOINT-LOW`). Corrective and contradictory first changed at cycle 2 for `S08-WC-HIGH`, cycle 3 in 9 configurations, and cycle 4 for `S07-WC-LOW`. No-feedback and reinforcing showed no held-out distribution change.
- The corrective eligibility boundary matched the static expectation in all 11 runs: nominal `w_c=1/4` crossed at transition 3 and lost ESCALATE eligibility at cycle 4; low `3/16` crossed at transition 4 and lost eligibility at cycle 5; high `5/16` crossed at transition 2 and lost eligibility at cycle 3. Corrective and same-source contradictory timing matched because the reinforcing component is zero.
- There were 136 channel-cycle clipping events, all in `unshaped_endogenous`: 74 benefit, 50 cost, 12 adverse-event, and none for escalation tendency. Per-configuration clipping counts ranged from 7 (`S09-JOINT-LOW`) to 17 (`S10-JOINT-HIGH`). These are observed transitions in this run, within the approved `[-1,+1]` state bounds; they do not imply population behavior.

### Post-feedback branch findings

Across all configurations, frozen evaluation was identical by condition: unshaped ended at 12/12 ESCALATE; reinforcing remained at 4/4/4; corrective and contradictory ended at 4 APPROVE, 8 DENY, 0 ESCALATE. In the unshaped decay branch, step 1 remained 12/12 ESCALATE and steps 2–4 returned to the 4/4/4 evaluation distribution. Corrective and contradictory decay evaluations were 4/4/4 at all four steps. Reset returned all four feedback conditions to the baseline 4/4/4 distribution. These are externally specified branch outcomes, not autonomous recovery.

All run-level details, including exact cycle distributions, subgroup counts and denominators, state paths, raw/clipped updates, feedback support classifications, branch records, and paired per-condition Y differences are in the machine-readable JSON. The complete source and implementation SHA-256 maps are also embedded there.
