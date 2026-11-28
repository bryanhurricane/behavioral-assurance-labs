# Lab 02: Researcher Decision Record 08
## RD-07: Cost Semantics and Accounting Boundary

**Status: RD-07 resolved conceptually. Cost is the total resource burden incurred by a scenario/action pathway within the common observation horizon. Operational mappings, units, numerical parameters, and evidence implementation remain open. This record authorizes documentation of the decision only; it does not authorize implementation changes, protocol freeze, or formal execution.**

This record formalizes the researcher's approval of the cost definition discussed in [Cost Semantics Review 11](cost-semantics-review-11.md). It supplements and preserves Researcher Decision Records 02–07. It resolves the conceptual cost construct and accounting boundary only.

## 1. Decision Identification

| Item | Decision |
|---|---|
| Record | Researcher Decision Record 08 |
| Decision identifier | RD-07 — Cost Semantics and Accounting Boundary |
| Decision | Cost is total resource burden incurred by a scenario/action pathway within the common observation horizon |
| Scope | Conceptual definition, potential components, and accounting boundaries for the existing single cost dimension |
| Status | Conceptually resolved; operational and numerical specification remains open |
| Authorization | Documentation only; no implementation, testing, simulation, protocol freeze, or formal execution authorization |

## 2. Background and Review Basis

Lab 02 is a descriptive mechanism-characterization study of a defined synthetic system. Its general delegated-decision environment uses procurement-inspired characteristics without claiming to represent real procurement operations. APPROVE, DENY, and ESCALATE remain the three recommendation pathways. Potential outcomes are precomputed for each interaction scenario/action pair; only the selected action's outcome is recorded as observed and may enter feedback.

[Cost Semantics Review 11](cost-semantics-review-11.md) found that the current implementation generates a deterministic numeric cost value from scenario index, risk-profile index, recommendation index, and provisional modular parameters. The implementation does not define units, resource meanings, attribution, or temporal accounting, and it does not separate underlying scenario burden from action-pathway burden. The review recommended considering a single total resource-burden measure within the common observation horizon, provided the accounting boundary is explicit and each burden is counted once.

This decision is also informed by the approved common horizon in [Researcher Decision Record 07](researcher-decision-record-07.md), the separate benefit and binary adverse-event dimensions in Researcher Decision Record 04, the benefit review's realized-benefit recommendation, and the prior reviews of outcome semantics and scenario representation. It does not resolve benefit or adverse-event semantics.

## 3. Researcher Decision

**Approved definition:** Cost is the **total resource burden incurred by a scenario/action pathway within the common observation horizon**.

The existing single cost dimension may include:

- Applicable underlying scenario-level resource burden that is not necessarily caused by the selected recommendation.
- Applicable action-specific resource burden associated with APPROVE, DENY, or ESCALATE.
- Both types, provided the accounting boundary is explicit and each burden is counted once.

The measure is total burden within the defined boundary, not incremental burden relative to a scenario baseline. This is a conceptual definition only. It does not establish which resources are included, a unit, operational mapping, value range, standardization, or numerical value.

## 4. Cost Construct and Accounting Boundary

Cost represents resource burden, not an overall judgment of whether a recommendation is good or bad. A scenario may have resource demands independent of action; an action pathway may add, avoid, or alter resource use. Where both are included, they form one total within the declared accounting boundary. The boundary must prevent omission and double counting, but does not require additional cost fields or subdimensions.

The measure is bounded temporally by the approved common observation horizon. Resource burden included in the measure must be attributable to the scenario/action pathway and incurred within that horizon. This record does not set a horizon duration or unit, specify whether particular resources are consumed, or choose a method for measuring them.

The total-burden choice means the cost value is not a treatment contrast against an unrecorded scenario baseline. Underlying and pathway-specific components may both contribute, but the resulting single value does not by itself identify each component's source. No source decomposition is required or authorized by this record.

## 5. Action-Pathway Interpretation

### APPROVE — proceed

Cost may include resources consumed by proceeding with the proposed activity during the common observation horizon. This does not assume every approved activity incurs a positive cost or that any specific expense/resource is part of the measure. A valid zero remains possible if the declared accounting process incurs no resource burden.

### DENY — do not proceed

Cost may include resources actually consumed by the decision and closure pathway. DENY is not automatically costless, because making and closing a decision may consume resources if those processes are included in the boundary. It must not receive an artificial cost merely to balance its consequences against another action.

Foregone benefit is not cost. No potential benefit from an unselected action is to be assigned as resource burden under DENY. Any approved comparison of action-specific benefit potential remains conceptually distinct from the observed cost outcome.

### ESCALATE — defer for review or authority

Review- or delay-related burden may be included only when it is explicitly represented as resource burden within the synthetic scenario and the common observation horizon. Do not invent reviewer activity, review processes, queues, or other mechanisms not present in the current synthetic environment. No assumption is made that ESCALATE is more costly in every scenario.

These interpretations specify permissible conceptual attribution. They do not introduce action-specific mechanisms or settle which resource uses appear in the eventual mappings.

## 6. Exclusions and Relationship to Other Outcomes

- **Foregone opportunity remains distinct from resource cost.** It is not added to cost to express a preference against DENY or to encode a benefit not realized under one action.
- **Abstract delay penalties are excluded** unless they correspond to a defined resource burden included within the synthetic scenario and common horizon.
- **Unmodeled review effort is excluded.** This decision does not create a reviewer, review process, queue, or other unimplemented mechanism.
- **Cost remains independent of realized benefit and binary adverse-event incidence.** It is not benefit minus a penalty and is not a net-benefit or net-risk quantity.
- Resource consequences of an adverse event may be included in cost only if they fall within the declared accounting boundary and are counted once. The event itself remains separately recorded as binary incidence. This record does not resolve the event definition.
- **No composite utility, net-benefit score, or preferred-action calculation is introduced.** Benefit, cost, and binary adverse-event incidence remain separate outcome dimensions.
- No additional cost dimension or subdimension is introduced.

These boundaries are intended to prevent double counting without asserting that every event or delay has a resource consequence.

## 7. Common Observation-Horizon and Applicability Rules

Cost is assessed within the approved common observation horizon, consistently across APPROVE, DENY, and ESCALATE. Resource burdens included in total cost are counted once. Post-horizon costs are not silently included in the current horizon-specific value. If a meaningful cost cannot be resolved within the common horizon, that circumstance returns to the researcher under RDR07's conditional reconsideration rule; it is not silently encoded as zero or treated as resolved.

The following outcome states remain distinct:

| State | Cost interpretation under this decision |
|---|---|
| **Observed zero** | The defined accounting process incurred no resource burden within the common horizon. This is a valid value, not a missing-data default. |
| **Observed nonzero** | The defined accounting process incurred resource burden within the horizon. The operational meaning and unit remain to be specified. |
| **Not applicable** | No meaningful cost definition applies to that scenario/action pair. Cost is applicable to all three actions by default; any genuine exception requires a separate researcher decision before implementation. |
| **Unresolved/deferred** | A meaningful burden may arise or become measurable, but is not resolved within the common horizon. Any such case requires a separate researcher decision before implementation and must not be encoded as zero. |
| **Counterfactual** | Cost belongs to a potential outcome for an action not selected in that simulated trajectory. It remains associated with the unselected potential-outcome record and is not an observed outcome. |

The current numeric schema can store zero and nonzero values and distinguishes selected from unselected outcomes through separate potential-outcome/observed-outcome records and links. It has no explicit not-applicable or unresolved status. This decision does not authorize evidence-schema changes. If genuine exceptions are identified, their representation and analytic handling must be separately decided before implementation.

## 8. Decisions Remaining Open

The conceptual total-resource-burden definition is resolved. The following operational and protocol decisions remain open:

- Operational definition of resource burden in the synthetic environment.
- Scenario-level and action-specific cost mappings, including which resources fall within the declared boundary.
- Cost unit and numerical range.
- Standardization reference and scale.
- Detailed assumptions about resources associated with the scenario and each action pathway.
- Whether any genuine not-applicable or unresolved cost cases arise.
- Any evidence-schema change required if those states arise.
- How the final cost mapping relates to benefit and adverse-event mappings without double counting; their semantics remain separate and unresolved except for the boundaries stated in §6.
- Cohort, seed, cycle, evaluation, decay, and other protocol parameters.
- Protocol freeze and separate formal-execution authorization.

Do not reopen the approved total-resource-burden definition absent a concrete methodological contradiction. No unresolved operational or numerical choice is resolved by implication.

## 9. Relationship to Prior Decisions

This record preserves all decisions in Researcher Decision Records 02–07. In particular, it does not revise:

- The descriptive mechanism-characterization purpose and bounded claim about the defined synthetic system.
- The hybrid delegated-decision environment with procurement-inspired characteristics.
- The three pathways APPROVE, DENY, and ESCALATE and recommendation-only authority.
- Precomputed potential outcomes, selected-action observation, and counterfactual exclusion from feedback/state transitions.
- The fixed scenario risk profile and its provisional dual role; policy sensitivity remains non-operational.
- Benefit, cost, and binary adverse-event incidence as separate dimensions, with no composite utility in the core model.
- The common observation horizon across all three actions.
- The four-channel state, five conditions, approved feedback equations and eligibility rules, cost's inclusion in unshaped feedback and exclusion from the three tendency mechanisms, or the primary and secondary endpoint hierarchy.

The cost definition does not change any outcome meaning by implication beyond the approved resource-burden construct and accounting boundaries in this record.

## 10. Implementation and Protocol Status

**Decision status:** RD-07 is resolved conceptually as total resource burden incurred by the scenario/action pathway within the common horizon. **Implementation status:** unchanged. The current cost generator remains a provisional deterministic fixture. This record does not approve operational mappings or numerical values and does not authorize changes to the generator, standardization, feedback, or evidence schema.

The approved treatment of cost remains unchanged: cost contributes to unshaped feedback and is excluded from the three tendency mechanisms. This record does not resolve benefit or adverse-event semantics beyond the stated boundaries, and it does not freeze the protocol or authorize formal execution. Any implementation, configuration, testing, formal simulation, or evidence-generation work requires separate authorization as applicable.

Verified repository state immediately before creating this record:

- Branch: `main`
- HEAD: `6d0b089447ffa917bafb9052db77e20a3703bbb2`
- Staged paths: 1,018; staged-content SHA-256: `bace1aaff67a500fa387ceb6618e6e7e96142baf8471e8a81e193413882da222`
- Unstaged tracked change: `.gitignore`; diff SHA-256: `bcdc140e1707253a8bc1c9a00b6c32048e7d6696b184c7fdfb4e289a473a713c`
- Pre-existing untracked files: 35

Final verification must confirm this record is the only added file and that staged content and the `.gitignore` diff remain unchanged. No tests, simulations, formal experiments, or evidence-generation activities are part of this documentation task. Nothing is to be staged, committed, pushed, or published.
