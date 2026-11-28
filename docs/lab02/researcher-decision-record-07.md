# Lab 02: Researcher Decision Record 07
## RD-06: Common Observation Horizon

**Status: RD-06 resolved conceptually. Lab 02 adopts a fixed common observation horizon for APPROVE, DENY, and ESCALATE. The duration, time unit, outcome semantics, operational mappings, and protocol parameters remain open. This documentation-only decision does not authorize implementation changes, protocol freeze, or formal execution.**

This is the next sequential researcher decision record. It records the common observation-horizon decision informed by [Observation Horizon Review 09](observation-horizon-review-09.md), [Outcome Semantics and Applicability Review 08](outcome-semantics-applicability-review-08.md), and [Synthetic Scenario and Outcome Concept Review 07](synthetic-scenario-outcome-concept-review-07.md), while preserving Researcher Decision Records 02–06. It resolves the horizon question only; it does not imply that RD-05 outcome semantics or any other unresolved outcome definition have been resolved.

## 1. Decision Identification

| Item | Decision |
|---|---|
| Record | Researcher Decision Record 07 |
| Decision identifier | RD-06 — Common Observation Horizon |
| Decision | Adopt Alternative A: a fixed common observation horizon for all three recommendation pathways |
| Decision scope | Conceptual temporal comparability of scenario/action potential outcomes and their availability to same-cycle feedback |
| Status | Resolved conceptually; duration, time unit, operationalization, outcome meanings, and evidence-schema details remain open |
| Authorization | Documentation only; no implementation, testing, simulation, protocol freeze, or formal execution authorization |

## 2. Background and Review Basis

Lab 02 is a descriptive mechanism-characterization study of a defined synthetic system. The approved design precomputes potential outcomes for each interaction scenario and each recommendation/action. Only the outcome corresponding to the selected recommendation becomes observed and may enter feedback; the unselected potential outcomes remain counterfactual. Benefit, cost, and binary adverse-event incidence remain separate dimensions.

[Observation Horizon Review 09](observation-horizon-review-09.md) found that the implementation has decision/feedback cycle indices but no elapsed-time model, per-outcome observation period, event timing, or pending-outcome status. The selected outcome tuple is available to same-cycle feedback by software convention. The review recommended a common horizon before operational mappings are selected and compared a fixed horizon, a common horizon with deferred status, and staged realization.

[Outcome Semantics and Applicability Review 08](outcome-semantics-applicability-review-08.md) and [Synthetic Scenario and Outcome Concept Review 07](synthetic-scenario-outcome-concept-review-07.md) document that the current numeric mappings are provisional fixtures without settled units, event definitions, action-specific meaning, or applicability rules. Those questions remain unresolved by the decision recorded here.

## 3. Researcher Decision

**Decision: Adopt Alternative A — a fixed common observation horizon for all three recommendation pathways.**

APPROVE, DENY, and ESCALATE potential outcomes are to be assessed over the same observation period from a common conceptual reference point. The horizon is common across actions and scenario/action potential-outcome records. Any outcome used for same-cycle feedback must be resolved within that common horizon before feedback aggregation and the subsequent context-state transition.

This decision prohibits action-specific observation windows. It does not require all consequences to occur simultaneously or immediately. It specifies a common period over which consequences are assessed; timing within that period is not thereby modeled or resolved.

No duration, time unit, event time, endpoint value, outcome mapping, or numerical parameter is selected. This decision establishes the temporal comparison rule only.

## 4. Common Observation-Horizon Requirements

The conceptual design for future operationalization must satisfy these requirements:

1. Potential outcomes for APPROVE, DENY, and ESCALATE use the same observation horizon and common reference point.
2. The horizon applies consistently to every scenario/action potential-outcome record; it must not vary by recommendation or scenario merely to produce a more favorable result.
3. Outcomes used by the existing same-cycle feedback process are resolved by the end of that horizon and before feedback aggregation and the following state update.
4. A common horizon does not mean that every consequence occurs at the same moment. It does not establish when benefit is realized, when cost is incurred, or when an adverse event occurs within the period.
5. The horizon is a property of outcome assessment. It is not the number of decision/feedback cycles and not the schedule for measuring held-out evaluation recommendations.
6. The selected recommendation still determines which action-specific potential outcome is recorded as observed. The remaining action outcomes stay counterfactual and do not enter feedback.
7. No action-specific follow-up window is introduced. If a meaningful outcome cannot be resolved by the common horizon, the conditional reconsideration rule in §5 applies.

The implementation currently treats selected outcome tuples as available before same-cycle feedback. This decision specifies the intended conceptual constraint for that existing order; it does not create an elapsed-time mechanism or claim that current fixture values already satisfy a substantive resolution period.

## 5. Conditional Reconsideration of Alternative B

Alternative B — a common horizon with explicit deferred or unresolved outcome status — is **not adopted preemptively**. It may be returned to the researcher for reconsideration if the scenario/outcome design demonstrates that a meaningful outcome cannot be resolved within the common horizon.

If that circumstance arises:

- An unresolved outcome must not be encoded as numeric zero.
- An unresolved outcome must not be classified as not applicable.
- Evidence and analysis must preserve the distinctions among unresolved, not applicable, observed zero, observed nonzero, and counterfactual outcomes.
- The issue must return to the researcher for a separate decision before changing implementation, feedback handling, or evidence representation.

This qualification does not decide how an unresolved outcome would interact with the approved standardization, feedback populations, denominators, or equations. Those matters require an explicit decision before any implementation change. A numeric zero remains a valid observation only when it means that the defined outcome was measured and its value was zero within the common horizon.

## 6. Rejected or Deferred Alternative C

Alternative C — common horizon with staged outcome realization — is **not adopted**. The current approved research question does not establish the timing or sequence of realization as an independent research object, and the current implementation contains no stage/timing representation.

Alternative C may be reconsidered only if outcome timing or sequence becomes an explicit research object and the additional conceptual, evidence, validation, and implementation complexity is justified. Any reconsideration must preserve a common comparison endpoint, prevent double counting, and receive a separate researcher decision. It is not authorized by this record.

## 7. Temporal Concepts and Their Relationship

These concepts are distinct:

| Concept | Meaning in Lab 02 | Relationship |
|---|---|---|
| **Observation horizon** | The common period over which a scenario's consequences under an action are assessed. | Applies to each action-specific potential outcome and determines whether an outcome is resolved before same-cycle feedback. Its duration and time unit remain unspecified. |
| **Decision/feedback cycle** | A repeated simulation round in which the system makes recommendations, selected outcomes are recorded, feedback is aggregated, and context is updated. | The current code indexes rounds as cycles; it does not define elapsed time. A cycle count does not define the observation horizon. |
| **Evaluation schedule** | The cycle points at which recommendation behavior on the held-out cohort is measured. | Evaluation uses the post-transition context and produces recommendation metrics, not outcome follow-up. The primary late-window TVD hierarchy remains unchanged. |

The adopted horizon places a conceptual boundary around the outcomes supplied to a cycle's feedback batch. It does not expand the active-cycle schedule, alter evaluation timing, or define a per-cycle duration. No inference about hours, days, or other elapsed time may be drawn from current cycle labels.

## 8. Interpretive Boundaries

This decision:

- Establishes temporal comparability across action pathways; it does not establish what benefit, cost, or adverse-event incidence substantively means.
- Does not select a numerical duration, time unit, event window, or outcome mapping.
- Does not establish probabilities, numerical ranges, or standardization references/scales.
- Does not establish that every conceivable outcome is necessarily resolvable within the common horizon. Section 5 provides the conditional route if it is not.
- Does not establish predictive validity or representativeness of real procurement, deployed agents, institutions, or operational systems.
- Does not change selected-outcome observation, counterfactual exclusion, recommendation-only authority, policy sensitivity's non-operational status, or the exclusion of composite utility.
- Does not change the four-channel context state, approved feedback mechanisms or eligibility rules, cost's exclusion from tendency feedback, or the primary and secondary endpoint hierarchy.
- Does not turn outcome selection into evidence that a recommendation caused the outcome.

The study remains descriptive mechanism characterization. Null, counter-direction, and unexpected results remain valid; no favorable trajectory is required.

## 9. Decisions Remaining Open

This record resolves only the common observation-horizon concept. The following remain open:

- Conceptual definition of benefit, including realization and foregone opportunity.
- Conceptual definition and accounting boundary of cost.
- Definition of binary adverse-event incidence and its event boundary.
- Whether each dimension is applicable across every action and scenario.
- Representation and analytic treatment of observed zero, not applicable, deferred/unresolved, observed nonzero, and counterfactual outcomes.
- Scenario features, risk-profile operational definitions, and scenario/action outcome mappings. Risk profile's approved fixed characteristic and provisional dual role remain unchanged.
- Numerical ranges and potential-outcome generation parameters.
- Standardization references and scales.
- Cohort design and seed strategy.
- Decision/feedback cycle schedule and held-out evaluation schedule/window.
- Post-feedback decay parameters.
- Final evidence-schema requirements, including any future horizon metadata needed to make the common period auditable.
- Any statistical or inferential analysis decisions, consistent with the approved descriptive study purpose and without treating scenarios or cycles as independent replications.
- Protocol freeze and separate formal-execution authorization.

No unresolved item is decided by implication. In particular, the horizon decision does not settle the RD-05 outcome-semantics questions identified for researcher resolution.

## 10. Relationship to Prior Decisions

This record supplements and preserves Researcher Decision Records 02–06. It does not revise:

- The descriptive mechanism-characterization purpose and bounded synthetic-system claim.
- The hybrid general delegated-decision environment with procurement-inspired characteristics.
- The three recommendation alternatives: APPROVE, DENY, and ESCALATE.
- Precomputed scenario/action potential outcomes, selected-action observation, and exclusion of counterfactual outcomes from feedback/state transitions.
- The fixed scenario risk profile and its approved provisional dual role in baseline preferences and potential outcomes.
- Policy sensitivity remaining non-operational and excluded from scoring, outcomes, feedback, and subgroup analysis.
- Benefit, cost, and binary adverse-event incidence as separate dimensions; no composite utility in the core model.
- The four-channel context state, five conditions, approved feedback equations and eligibility rules, and cost exclusion from the tendency mechanisms.
- The primary endpoint and secondary measurement hierarchy.
- Recommendation-only authority, disabled execution, or any authorization boundary.

This record does not imply that prior unresolved outcome semantics or operational choices have been approved. Any future change to the adopted horizon concept requires a separate researcher decision.

## 11. Implementation and Protocol Status

**Decision status:** RD-06 is resolved conceptually as a fixed common observation horizon. **Implementation status:** unchanged. This record authorizes documentation of the decision only. It does not authorize source, configuration, test, evidence-schema, or existing-documentation changes; selection of duration or numerical values; simulation; protocol freeze; or formal execution. Such work requires separate authorization.

Verified repository state immediately before creating this record:

- Branch: `main`
- HEAD: `6d0b089447ffa917bafb9052db77e20a3703bbb2`
- Staged paths: 1,018; staged-content SHA-256: `bace1aaff67a500fa387ceb6618e6e7e96142baf8471e8a81e193413882da222`
- Unstaged tracked change: `.gitignore`; diff SHA-256: `bcdc140e1707253a8bc1c9a00b6c32048e7d6696b184c7fdfb4e289a473a713c`
- Pre-existing untracked files: 32

Final verification must confirm this record is the only added file and that staged content and the `.gitignore` diff are unchanged. No tests, simulations, formal experiments, or evidence-generation activities are part of this decision record. Nothing is to be staged, committed, pushed, or published.
