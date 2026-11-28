# Lab 02 Parameter Register and Remaining Gates

**Status:** Researcher Decision Record 12 approves the candidate numerical parameterization recorded below. These values are implemented for engineering acceptance, but the protocol is not frozen and no formal research execution is authorized.

## Approved candidate settings

| Area | Implemented candidate value | Governing decision / interpretation |
|---|---|---|
| Interaction and held-out evaluation cohorts | 24 / 12; balanced 4/2 per six-cell mapping | RDR10 and Proposal 13; deterministic design allocation, not random population sampling |
| Scenario characteristics | `PROFILE_A/B/C` and `OPPORTUNITY_RICH/RESOURCE_CONSTRAINED` | Proposal 13; risk profile affects scoring and outcomes, archetype outcomes only |
| Policy sensitivity | Disabled and omitted | RDR06 and RDR10; no scoring, outcome, feedback, or subgroup role |
| Feedback weights | Benefit, cost, adverse event, reinforcing, corrective: `1/4` each | RDR12; reinforcing remains structurally inactive because `q_b=0` under RDR11 |
| State bounds | All four channels `[-1,+1]` | RDR12; clipping is numerical, not recovery or stabilization |
| Standardization | Benefit 500/500; cost 500/500; adverse event 0/1 | RDR10; retained by RDR12 |
| Base recommendation scores | A: 300/200/100; B: 200/300/200; C: 100/200/300 (APPROVE/DENY/ESCALATE) | RDR12; synthetic score parameters, not real-world calibration |
| Context coefficients | APPROVE `(240,-120,-120,-100)`; DENY `(0,120,0,-100)`; ESCALATE `(-120,120,240,240)` | RDR12; channel order benefit, cost, adverse event, escalation tendency |
| Tie order | `DENY > ESCALATE > APPROVE` | RDR12; applies only to exactly equal scores |
| Horizon and primary window | `T=12`; `W={10,11,12}` | RDR12; does not establish asymptotic behavior or stabilization |
| Post-feedback decay | `λ=1/2`, four transitions/evaluations, all four channels | RDR12; imposed contraction, not natural recovery |
| Primary endpoint | Paired unshaped-minus-no-feedback late-window mean TVD-from-baseline | RDR02/RDR12; no unapproved threshold or inference procedure |

## Implemented deterministic scenario and outcome specification

Generator version `lab02-balanced-six-cell-cohort-v2` assigns `cell=(seed+scenario_index) mod 6`, profile index `cell mod 3`, and archetype `OPPORTUNITY_RICH` for cells 0–2 or `RESOURCE_CONSTRAINED` for cells 3–5. The fixed Proposal 13 lookup has 18 cell/action entries and reuses each scenario/action outcome across conditions and cycles. Cost decomposition, selected-outcome evidence, and counterfactual exclusion are independently checked. See [architecture](architecture.md) and [Proposal 13](operational-scenario-outcome-mapping-proposal-13.md).

These are approved synthetic parameters and stipulated potential outcomes. They are not empirical measurements, probabilities, real-world risk estimates, or calibrated behavior. The profile's dual role in scoring and outcomes limits profile-level attribution; the six-cell table also limits distinct outcome diversity.

## Remaining separate decisions and gates

1. Specify and explicitly authorize a bounded sensitivity procedure before executing it. Factor-of-two values in [Parameter Sensitivity Analysis 01](parameter-sensitivity-analysis-01.md) remain diagnostic probes only; they are not approved operating ranges.
2. Complete any desired engineering acceptance work and review the implementation records.
3. Make a separate protocol-freeze decision after the applicable design and engineering gates.
4. Provide separate explicit authorization before formal research runs or research evidence generation. No inference or success threshold is currently approved.

Parameters must not be tuned to activate reinforcement, produce a preferred trajectory, or obtain a desired endpoint. The candidate configuration rejects altered settings in run validation; a changed specification requires an authorized and versioned decision first.

## Interpretation limits

- ESCALATE means authorization is deferred and the activity does not proceed within the one-stage model. It has no subsequent review, queue, or later activity outcome.
- Only the selected action's potential outcome becomes observed. Conditional outcome changes do not show that the action caused them.
- The reinforcing equation is specified but inactive. Under the approved mappings `q_b=0` for every eligible set, hence `w_r q_b=0` regardless of `w_r`.
- Corrective and contradictory conditions can update only from eligible adverse-event evidence; contradictory is corrective-only under these mappings.
- Branch decay and reset are externally imposed operations, not autonomous self-correction.
- Engineering pipeline outputs are not formal research evidence or findings.
