# Lab 02 Implementation and Research Status

**Protocol status:** Frozen by approved Researcher Decision Record 14 (RDR14).  
**Research evidence status:** The RDR13 bounded sensitivity and coherence screen is complete and retained.  
**Execution authorization:** The protocol freeze does not authorize additional research execution. Retained evidence may be inspected and validated.

## Implemented and retained

- Versioned six-cell assignment using `cell=(seed+scenario_index) mod 6`; 24 interaction scenarios balance four per cell, and 12 held-out scenarios balance two per cell.
- Fixed risk profile and case archetype fields, with archetype excluded from recommendation scoring and policy sensitivity disabled.
- Complete Proposal 13 lookup, including integer GU, total RU, the underlying/action resource decomposition, and binary event outcome for every one of the six cells and three actions.
- Fixed selected-outcome pathway: all potential outcomes exist before active cycles; only the selected action is observed and used. Other potential outcomes remain counterfactual.
- Approved feedback weights, state limits, score table and coefficients, tie order, schedule, primary window, and post-feedback decay values. RDR10 standardization values are retained.
- Baseline `e(0)` measurement, active interaction/evaluation sequencing, per-cycle `e(t)` and descriptive `d(t)`, subgroup composition and ordering records, and no-feedback invariance.
- Support/denominator reporting and separate tendency components. The Proposal 13 lookup makes `q_b=0`; reinforcing is structurally inactive, and contradictory feedback is corrective-only when adverse evidence is eligible.
- Separate independent validator reference calculations, immutable run directories, checksums with the defined exclusion boundary, deterministic run comparison, and nondestructive transient reset.
- The completed RDR13 bounded sensitivity and coherence screen: 11 seed-0 configurations, five conditions per configuration, 55 unique configuration-condition trajectories, and 11/11 independently validated runs.

## Engineering verification

The retained implementation-status record documents 14 Lab 02 foundation tests and 45 repository tests passing at the time of verification. These engineering tests are distinct from formal research runs and retained research evidence. See the RDR14 decision record and the consolidated sensitivity report for the controlling research status and results.

## Interpretation limits

- The 11 configurations share one deterministic seed-0 cohort. They are not independent replications and do not support population-level parameter-robustness claims.
- The fixed lookup includes six distinct scenario cells; larger cohorts repeat their outcome types.
- Risk profile affects both score preference and outcome assignment, limiting attribution of profile contrasts.
- Outcomes are stipulated potential outcomes and do not provide causal attribution, event probabilities, real-world calibration, or representativeness.
- Reinforcing feedback cannot be activated by changing its weight under the approved mapping.
- Computational reproduction and independent validation check implementation consistency against the specified rules. They do not establish that the specification is conceptually correct or that the findings generalize to real systems.

## Governing documents

- [RDR14: Protocol freeze and approved bounded sensitivity/coherence screen](researcher-decision-record-14.md)
- [Architecture and system boundaries](architecture.md)
- [Usage and retained-evidence inspection](usage.md)
- [Consolidated sensitivity report](../../outputs/lab02/sensitivity-analysis-01/sensitivity-report.md)
