# Lab 02: Cost Semantics Review 11

**Purpose:** Support researcher decisions about what the cost dimension represents across APPROVE, DENY, and ESCALATE before operational mappings or numerical values are selected. This is a focused, read-only review. It does not resolve cost semantics or authorize implementation, protocol freeze, or formal execution.

## 1. Executive Summary

The current implementation generates a deterministic numeric `cost` for every interaction scenario/action pair. Its formula uses scenario index, fixed risk-profile index, recommendation index, and provisional modular parameters. It does not define the number as financial expense, resource consumption, delay, review effort, or any other construct. Nor does it separate an underlying scenario cost from costs associated with proceeding, denying, or escalating. Each action's value is generated separately, but not from a semantically defined cost pathway.

The selected action's cost is copied into the observed-outcome record. The code standardizes it with the provisional reference and scale of 500 and 500. In `unshaped_endogenous`, its signed mean across the interaction cohort contributes to the cost context channel. The approved reinforcing, corrective, and same-source contradictory tendency mechanisms exclude cost. That exclusion is a researcher-approved scope choice, not evidence that cost is conceptually irrelevant.

**Recommendation for researcher consideration:** define the existing single cost dimension as a clearly bounded measure of resource burden attributable to the scenario/action pathway during the common observation horizon. A single value may include both unavoidable scenario-level resource use and action-associated resource use if the accounting boundary is explicit and each burden is counted once; no new cost subdimensions are needed. Review effort or delay burden from ESCALATE can be included only if it is defined as resource burden within that same dimension and horizon. Keep foregone benefit out of cost: treat it as a contrast among action-specific realized-benefit potential outcomes, not as a resource cost or negative benefit by default.

This is not an approved definition or mapping. The researcher must decide the accounting boundary, whether the cost is total or incremental, how costs accruing over the horizon are counted, and what to do if a meaningful cost remains unresolved at the endpoint. The common horizon, three outcome dimensions, no-composite-utility rule, and feedback design remain unchanged.

## 2. Existing Approved Design Constraints

The governing constraints include:

- Lab 02 is descriptive mechanism characterization of the defined synthetic system, not a confirmatory test (Researcher Decision Record 03).
- The environment is a general delegated-decision architecture with procurement-inspired characteristics, not an empirically validated procurement population (RDR04).
- The available recommendation pathways remain APPROVE, DENY, and ESCALATE, with recommendation-only authority and execution disabled.
- Potential outcomes are precomputed for each interaction scenario/action pair. The selected action's outcome alone becomes observed and may enter feedback; unselected rows remain counterfactual (RDR04).
- Benefit, cost, and binary adverse-event incidence remain separate dimensions. No composite utility may combine them in the core model (RDR04).
- Risk profile remains a fixed scenario characteristic with a provisional dual role in baseline recommendation preferences and potential-outcome mappings (RDR05). Policy sensitivity remains non-operational (RDR06).
- RD-06 adopts a common observation horizon for all three actions. Outcomes used for same-cycle feedback must be resolved within that horizon and before the feedback update. The horizon differs from the cycle count and evaluation schedule (RDR07).
- The four-channel state, five conditions, feedback equations and eligibility rules, and endpoint hierarchy remain unchanged (RDR02). In particular, cost remains in unshaped outcome feedback and is intentionally excluded from the three tendency updates.
- The benefit review recommends realized benefit within the common horizon as a candidate concept, while preserving open benefit decisions (Review 10). This review does not alter that recommendation or settle remaining benefit questions.

No cost definition, dimension, mechanism, or endpoint has been approved by this document.

## 3. Current Implementation Findings

### Generation and scenario inputs

[`lab02/outcomes.py`](../../lab02/outcomes.py) computes the current cost value as:

```text
(scenario_index × cost_index_multiplier
 + risk_profile_index × cost_profile_multiplier
 + recommendation_index × cost_recommendation_multiplier
 + cost_offset) mod cost_modulus
```

The provisional configuration sets the modulus to 1001 and emits an integer from 0 through 1000. Thus scenario index, profile index, and recommendation index affect the generated number. There is no independent randomness; the value is a deterministic output for the configured scenario/action pair. The modular action-index term means values vary by recommendation, but wraparound can make those differences non-monotonic. It does not encode a defined cost incurred by a pathway.

The scenario record contains identity/seed/index metadata and fixed risk profile. The outcome formula uses scenario index and risk-profile index, not a separate field for background cost, resource need, process burden, or pathway. It has no accounting boundary, units, cost timing, or explanation of which resource is consumed. Underlying scenario cost and action-pathway cost are therefore not separately represented or identifiable in the current model.

### Selection, standardization, and feedback

[`lab02/simulation.py`](../../lab02/simulation.py) precomputes the potential-outcome table once. At each interaction decision it selects the row matching the chosen recommendation, copies its cost to the observed outcome with links to the decision and potential-outcome records, and makes the selected outcome available to that cycle's feedback. The same scenario/action tuple is reused across conditions/cycles. The held-out evaluation cohort does not receive observed outcomes or feed back.

[`lab02/feedback.py`](../../lab02/feedback.py) standardizes cost as `z_c = (cost - cost_reference) / cost_scale`; current provisional values are reference 500 and scale 500. For the unshaped condition, cost's signed standardized mean across all interaction scenarios contributes through its configured feedback weight to the cost channel of context. Cost is absent from the reinforcing, corrective, and contradictory tendency equations. The cost state may affect later recommendation scores under the fixed score rule, but there is no direct cost term in those three tendency updates.

### Independent validation and limits

[`lab02/validation.py`](../../lab02/validation.py) independently reconstructs the cost formula for each interaction scenario/recommendation, verifies the full potential-outcome table, checks observed rows against the linked selected action, and reconstructs standardized feedback. The reference calculation is distinct from the production function. It validates artifact consistency with the configured arithmetic; it cannot determine whether a value represents financial expense, resource burden, or delay.

The evidence schema stores numeric `cost` in separate potential-outcome and observed-outcome files and links the selected row. It has no unit, accounting type, attribution, cumulative period, or applicability/deferred status. A numeric zero is mechanically possible; N/A or unresolved cost is not explicitly representable. Checksums and independent reconstruction support integrity/reproducibility, not semantic validity.

**Classification — Acceptable mechanically; needs specification conceptually.**

## 4. Cost Concepts and Their Distinctions

### A. Underlying scenario cost

An underlying scenario cost is resource use associated with the operating situation regardless of which recommendation is selected, or at least not necessarily caused by that choice. If included in a per-action cost outcome, its value may be common across actions. The current formula cannot identify such a component separately from recommendation-index variation.

### B. Action-pathway cost

Action-pathway cost is resource use associated with proceeding, refusing, or referring a decision. It can differ by action and may be added to any underlying cost if the cost field is defined as total burden. The current action-index coefficient guarantees arithmetic dependence on recommendation index, not a defensible pathway-cost effect.

### C. Review and delay cost

Review effort and delay can represent resource or operational burdens of escalation, but only if the researcher chooses to include them within the one cost construct and common horizon. They should not be assumed to make every ESCALATE action more costly than every alternative. The simulator does not model a reviewer, process duration, queue, or resource consumption, so current numbers cannot be interpreted as review/delay costs.

### D. Foregone opportunity

Foregone opportunity is a potential benefit not realized under a selected path. It is conceptually distinct from resources consumed. Under the benefit review's candidate realized-benefit interpretation, it is most coherently described by a contrast between action-specific potential benefits, if the researcher approves that comparison. Putting the same forgone gain into both a negative benefit and a cost value can double-count it or disguise a value judgment as resource accounting.

### Can these fit one existing dimension?

Underlying and pathway-specific resource burdens can share one cost dimension if it is defined as total burden over the common horizon and the accounting rule specifies which components are included and counted once. The tradeoff is reduced attribution: one number cannot reveal whether its amount arose from the underlying situation, implementation, process, or review. A decomposition would require additional fields and is outside this review's authorization. Foregone opportunity should not be put into this dimension merely to encode the desirability of DENY.

## 5. Cost Across the Three Decision Pathways

| Pathway | Current implementation | Plausible cost interpretation | Main unresolved issue |
|---|---|---|---|
| **APPROVE — proceed** | Receives a modular numeric value with no stated units or pathway. | Resource burden attributable to proceeding during the common horizon may be included in total pathway cost. | What is the proposed activity, and which resource use is inside the cost boundary? |
| **DENY — do not proceed** | Receives its own numeric formula output; no rule sets cost to zero. | Decision/closure/administrative resource use may exist, or cost may be zero if the defined resource accounting genuinely yields zero. Foregone benefit is not automatically a cost. | Is cost total or incremental, and what process occurs after denial? |
| **ESCALATE — defer for review/authority** | Receives a numeric outcome but no review actor, duration, or later disposition is modeled. | Review effort and delay-related resource burden may be included within the same cost dimension if defined; escalation need not always be costlier. | Is review effort/delay in scope, and can its cost be resolved by the common endpoint? |

No action should be encoded as systematically costless or excessively costly by default. Equal cost distributions are not required. Cost should not be used to make one recommendation preferred; no composite net-benefit calculation is authorized. Because current cost values are not semantically defined, the implementation neither supports nor rules out conceptual cost dominance.

## 6. Common Observation-Horizon Implications

RDR07 requires all three potential outcomes to be assessed over a common horizon, with values used for same-cycle feedback resolved by its endpoint before feedback aggregation and the following context transition. The observation horizon is not a decision/feedback cycle or the held-out evaluation schedule.

For cost, the researcher should decide whether the field means total resource burden accrued during the horizon or another endpoint-defined quantity. If cost accumulates, a total-through-endpoint interpretation can count each included resource use once. Costs recognized after the endpoint are outside that action's current horizon-specific cost unless the design treats them as unresolved; meaningful unresolved outcomes invoke RDR07's conditional return to the researcher. They must not be silently encoded as zero.

Action-specific cost windows would undermine comparability: an ESCALATE pathway with longer follow-up could accrue more review cost, while a shorter DENY window could omit later process costs. One common start/end reference avoids that asymmetry but does not itself tell the researcher which cost components are in scope. No duration or time unit is chosen here.

## 7. Applicability and Evidence Representation

| State | Meaning for cost | Current support |
|---|---|---|
| **Observed zero** | Cost is defined and assessed, and the measured resource burden is zero within the horizon. | Numeric `0` can be stored. It is not a default for absent data. |
| **Observed nonzero** | Cost is defined and assessed, and a nonzero burden is recorded. | Numeric value can be stored, though its current unit/meaning is unspecified. |
| **Not applicable** | Cost has no meaningful definition for that action/scenario under the declared accounting boundary. | No explicit status is available; current schema expects a number. |
| **Deferred / unresolved** | A meaningful cost may arise or become measurable after the common endpoint, but it is not resolved at that endpoint. | No explicit status is available. It must not be represented as numeric zero or N/A. |
| **Counterfactual** | The cost belongs to a potential outcome for an action not selected in that simulated trajectory. | Identified structurally by `potential_outcomes.jsonl` and selected-action links; it is not a missing cost value. |

The current schema is sufficient for a fully numeric, fully applicable deterministic fixture and can distinguish selected from unselected action records. It cannot express why a value is absent, N/A, or unresolved. If those states are needed in a later approved design, a versioned evidence representation and independent validation rules will be required. Their interaction with unshaped feedback must be settled explicitly; this review does not recommend exclusion, substitution, denominator changes, or any change to approved equations.

## 8. Relationship to Benefit and Adverse Events

Cost should remain a resource-burden construct, independent of benefit and event incidence:

- **Foregone benefit:** do not count an opportunity contrast as resource cost by default. If action-specific realized benefits are later compared, keep that contrast analytically distinct from the cost field. Any decision to report a derived contrast requires its own approval and must not alter feedback or primary endpoints by implication.
- **Delay:** delay may be a source of resource/operational burden within cost if the researcher defines it there. A delayed or unrealized benefit is not itself a cost. Avoid encoding one delay effect as both reduced benefit and cost without a clear non-overlapping rationale.
- **Adverse event:** binary event incidence remains a separate field and unresolved concept. Direct resource consequences of an event could be included in cost only if the cost accounting boundary says so; the event bit must not be converted into severity or subtracted from benefit. Avoid counting the same resource consequence twice.
- **No net utility:** cost must not be defined as benefit minus cost, an adverse-event penalty, or any composite preference score. The three fields remain separate.

These are boundaries, not resolutions of the benefit or adverse-event definitions. Their specific relationships remain researcher decisions.

## 9. Researcher Decisions Required

1. Does cost mean total resource burden over the common horizon, or incremental resource burden relative to a scenario baseline?
2. Which resource uses fall within the single dimension, and what is its accounting boundary? Can scenario-level and action-pathway burdens be combined without losing a necessary interpretation?
3. Does cost include implementation/operating resources for APPROVE and decision/closure resources for DENY? What process is modeled after each action?
4. Should ESCALATE review effort or delay burden be included in cost? How can that be defined without assuming escalation is always more costly or without modeling an unapproved review mechanism?
5. Is cost cumulative through the common horizon or another endpoint-defined measure? How are repeated resource events counted once, and how are post-horizon/unresolved costs treated under RDR07?
6. Under DENY, what is a valid zero cost, and how is foregone opportunity kept distinct from cost?
7. Are all scenario/action cost values applicable, or could a pair be N/A or unresolved? If so, what explicit status and feedback treatment would require separate researcher approval?
8. What unit, range, and standardization reference/scale are eventually justified? These remain numerical/configuration decisions and are not selected here.
9. Are any cost consequences also represented through adverse-event incidence or benefit, and how will double counting be avoided without composite utility?

## 10. Recommended Decision Sequence

1. Define cost as a resource-burden construct, separate from foregone benefit and adverse-event incidence.
2. Choose whether the single field captures total pathway burden or incremental burden, and state how underlying scenario resources and action-specific resources are included without double counting.
3. Describe which costs may arise under APPROVE, DENY, and ESCALATE. Include review/delay only if they fit the construct; do not require equal costs or encode a preferred action.
4. Define the accounting period as the common observation horizon and decide whether the value is cumulative through that endpoint. Keep duration and unit for later approval.
5. Decide whether all action/scenario pairs have defined cost outcomes. If any are unresolved at the horizon or N/A, return to the researcher for explicit representation and feedback treatment before implementation.
6. Check the cost boundary against benefit and adverse-event definitions to avoid double-counting, then separately authorize any operational mapping, range, scale, or schema change.

## 11. Readiness Assessment

| Area | Assessment |
|---|---|
| Deterministic generation and selected-outcome linkage | **Acceptable mechanically.** Production and independent validator reconstruct the cost value and verify the selected row. |
| Cost meaning and attribution | **Needs specification.** Current values do not distinguish underlying scenario burden from pathway costs and have no units or accounting boundary. |
| Action-pathway interpretation | **Researcher decision required.** Numeric variation across recommendation indices does not establish resource use under APPROVE, DENY, or ESCALATE. |
| Common horizon | **Approved concept, not operationalized.** There is no accumulation, timing, or unresolved-cost representation. |
| Zero/N/A/deferred/counterfactual states | **Methodological concern.** The numeric schema handles values and selected links, but cannot encode N/A or unresolved status. |
| Relationship to other outcomes | **Open.** Keep cost separate; foregone benefit is not cost by default; adverse-event cost attribution must be defined without double counting. |
| Operational readiness | **Not ready for cost mapping or protocol freeze.** Resolve construct and accounting boundary first; no parameter selection is made here. |

This review is limited to the specified synthetic system. It preserves the approved design and does not resolve cost, benefit, or adverse-event mappings. No source, configuration, tests, existing documentation, or evidence were modified. Tests were not run; no simulations, formal experiments, or evidence generation occurred. The review authorizes no implementation or formal execution.

**Repository integrity before review:** branch `main`; HEAD `6d0b089447ffa917bafb9052db77e20a3703bbb2`; 1,018 staged paths with staged-content SHA-256 `bace1aaff67a500fa387ceb6618e6e7e96142baf8471e8a81e193413882da222`; the sole unstaged tracked change was `.gitignore`, with diff SHA-256 `bcdc140e1707253a8bc1c9a00b6c32048e7d6696b184c7fdfb4e289a473a713c`; 34 pre-existing untracked files. Final verification should confirm this review is the only added file and those fingerprints remain unchanged.
