# Lab 02 Implementation Status

**Implementation status:** Proposal 13 and RDR12 approved candidate settings implemented. The engineering acceptance suite passes. **Protocol status:** not frozen. Formal sensitivity execution, research runs, and evidence generation are not authorized by implementation authorization.

## Implemented

- Versioned six-cell assignment using `cell=(seed+scenario_index) mod 6`; 24 interaction scenarios balance four per cell, and 12 held-out scenarios balance two per cell.
- Fixed risk profile and case archetype fields, with archetype excluded from recommendation scoring and policy sensitivity disabled.
- Complete Proposal 13 lookup, including integer GU, total RU, the underlying/action resource decomposition, and binary event outcome for every one of the six cells and three actions.
- Fixed selected-outcome pathway: all potential outcomes exist before active cycles; only the selected action is observed and used. Other potential outcomes remain counterfactual.
- Exact RDR12 feedback weights, state limits, score table and coefficients, tie order, schedule, primary window, and post-feedback decay values. RDR10 standardization values are retained.
- Baseline `e(0)` measurement, active interaction/evaluation sequencing, per-cycle `e(t)` and descriptive `d(t)`, subgroup composition and ordering records, and no-feedback invariance.
- Support/denominator reporting and separate tendency components. The Proposal 13 lookup makes `q_b=0`; reinforcing is structurally inactive, and contradictory feedback is corrective-only when adverse evidence is eligible.
- Separate independent validator reference calculations, immutable run directories, checksums with the defined exclusion boundary, deterministic run comparison, and nondestructive transient reset.

## Engineering verification

`python3 -m unittest tests.test_lab02_foundation -v`: **14 tests passed**. `python3 -m unittest discover -s tests -v`: **45 repository tests passed**. Coverage includes exact mapping and cost decomposition, assignment balance/replay, scoring and tie-breaking, support and feedback rules, sequencing, endpoint and branches, independent run validation, tampering despite recomputed checksums, repeated-run equivalence, and reset preservation. The run-validation path independently validated all test-created temporary runs.

The tests and temporary files are engineering checks, not formal research runs or research evidence. No factor-of-two diagnostic probes were executed as a formal sensitivity analysis.

## Outstanding gates and limitations

- Bounded sensitivity procedure remains unspecified and requires separate explicit authorization.
- Protocol freeze remains outstanding.
- Formal experimental execution and research evidence generation remain unauthorized.
- The fixed lookup includes six distinct scenario cells; larger cohorts repeat their outcome types.
- Risk profile affects both score preference and outcome assignment, limiting attribution of profile contrasts.
- Outcomes are stipulated potential outcomes and do not provide causal attribution, event probabilities, real-world calibration, or representativeness.
- Reinforcing feedback cannot be activated by changing its weight under the approved mapping.

See [architecture](architecture.md), [parameter register](provisional-parameters.md), and [acceptance traceability](acceptance-traceability.md) for the implemented contracts and remaining gates.
