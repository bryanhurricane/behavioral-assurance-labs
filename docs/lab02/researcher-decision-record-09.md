# Lab 02: Researcher Decision Record 09
## RD-08: Binary Adverse-Event Incidence Semantics

**Status: RD-08 resolved conceptually. Lab 02 represents adverse-event incidence as a binary outcome indicating whether a defined adverse event occurs within the common observation horizon for a given scenario/action potential outcome. The event definition and operational mappings remain open. This record authorizes documentation only; it does not authorize implementation changes, protocol freeze, or formal execution.**

This record formalizes the researcher's approval following [Adverse-Event Semantics Review 12](adverse-event-semantics-review-12.md). It supplements and preserves Researcher Decision Records 02–08.

## 1. Decision Identification

| Item | Decision |
|---|---|
| Record | Researcher Decision Record 09 |
| Decision identifier | RD-08 — Binary Adverse-Event Incidence Semantics |
| Decision | Binary incidence of a defined adverse event within the common observation horizon |
| Scope | Meaning of binary values for each scenario/action potential outcome, including counterfactual and repeated-cycle interpretation |
| Status | Conceptually resolved; event definition and operational details remain open |
| Authorization | Documentation only; no implementation, testing, simulation, protocol freeze, or formal execution authorization |

## 2. Background and Review Basis

The approved design uses a general delegated-decision architecture with procurement-inspired characteristics and describes a synthetic system; it does not claim real-world predictive validity. Lab 02 remains a descriptive mechanism-characterization study (RDR03). Its three recommendation pathways remain APPROVE, DENY, and ESCALATE under the existing delegated-authority boundary.

[Adverse-Event Semantics Review 12](adverse-event-semantics-review-12.md) examined the current binary `adverse_event` value, potential-outcome structure, selected-outcome feedback, and independent validation. It found that the implementation deterministically generates a 0/1 value for every interaction scenario/action pair but does not define the event itself, event time, or operational observation period. The review recommended interpreting the field as incidence within the common horizon while leaving the event definition and mappings open.

The common horizon is approved in [Researcher Decision Record 07](researcher-decision-record-07.md). The cost construct is approved in [Researcher Decision Record 08](researcher-decision-record-08.md). Prior records preserve the three separate outcome dimensions, selected-outcome rule, four-channel state, feedback equations, condition set, and endpoint hierarchy.

## 3. Researcher Decision

**Approved conceptual definition:** Lab 02 represents adverse-event incidence as a binary outcome indicating whether a defined adverse event occurs within the common observation horizon for a given scenario/action potential outcome.

The binary values mean:

- **`1`:** the defined adverse event occurred within the common observation horizon.
- **`0`:** the defined adverse event did not occur within the common observation horizon.

This definition applies to the outcome associated with a particular scenario/action pair. The event definition itself must be specified before operational mappings or formal execution are authorized. This record does not name the event or select event assignments.

## 4. Binary Outcome Semantics

The dimension measures **incidence**, not severity. It does not distinguish event categories, grades, magnitude, or event count. The binary design is retained as sufficient for the current Lab 02 mechanism-characterization question: it supplies a simple occurrence/no-occurrence signal to the already approved feedback mechanisms without expanding the model.

The field is not a calibrated probability of an adverse event. A deterministic potential-outcome value of `1` records incidence in the synthetic specification for that scenario/action pair. A value of `0` records no defined event within the horizon; it does not assert that the action is universally safe or risk-free, nor does it assert that no event could occur outside the horizon.

The field does not establish a causal effect of a recommendation or action. Recording an event under a selected action does not by itself show that the recommendation caused the event. These limits apply to interpretation of all outputs and feedback signals.

## 5. Potential-Outcome and Repeated-Cycle Interpretation

This decision preserves the existing potential-outcome structure:

- Each interaction scenario/action pair has a precomputed adverse-event value.
- The recommendation selects which action's potential outcome becomes observed for that simulated decision.
- Only the selected action's observed outcome enters the feedback process.
- Values associated with unselected actions remain counterfactual and do not enter feedback or context-state transitions.
- The same scenario/action adverse-event value is reused across conditions and cycles.

Reuse represents a fixed potential outcome for that scenario/action pair. It is not a new event draw or a repeated independent event observation in each cycle. The record must not be described as an event history or as evidence that separate events occurred every time the same action/outcome pair is selected. No stochastic resampling, new event draws, or cycle-varying event outcomes are authorized.

## 6. Relationship to Benefit and Cost

The three outcome dimensions retain separate meanings within the common observation horizon:

- **Benefit:** gain actually realized within the horizon, subject to formal recording of the benefit decision. Preserved opportunity, foregone opportunity, and deferred benefit are not themselves realized benefit (Review 10; operational details remain open).
- **Cost:** total resource burden incurred by the scenario/action pathway within the horizon (RDR08).
- **Adverse-event incidence:** whether the defined adverse event occurred within the horizon (this record).

An adverse event may have resource consequences included in cost when those consequences fall within the approved accounting boundary and are counted once. Event occurrence itself is not a cost value. Do not assume every event has the same resource consequence, or that every resource burden implies an adverse event.

No composite utility, net-benefit, or net-risk measure is introduced. No outcome dimension substitutes for another.

## 7. Applicability and Unresolved States

The binary outcome is conceptually applicable across APPROVE, DENY, and ESCALATE. The same defined event concept applies to all three pathways; the event need not occur under every action, and equal incidence is not implied.

The following states remain distinct:

| State | Meaning |
|---|---|
| **Observed `0`** | The event definition applies, status is resolved, and no defined event occurred within the horizon. |
| **Observed `1`** | The event definition applies, status is resolved, and the defined event occurred within the horizon. |
| **Not applicable** | The event construct genuinely cannot apply to a particular case. This is not a zero. |
| **Unresolved or deferred** | Event status cannot be determined within the approved horizon. This is neither zero nor not applicable. |
| **Counterfactual** | The value belongs to an unselected action's potential-outcome record and was not observed in that trajectory. |

The current implementation stores numeric 0/1 values and uses record separation and selected-outcome links to distinguish observed from counterfactual outcomes; it has no explicit not-applicable or unresolved status. No such exception is authorized by this decision. If a genuine not-applicable or unresolved case arises during operational specification, stop and obtain a separate researcher decision before changing the schema or implementation. Do not silently encode it as zero.

## 8. Decisions Remaining Open

This record closes the conceptual meaning of binary incidence, but does not resolve:

- The precise definition of the adverse event.
- Operational criteria for determining whether an event occurred within the horizon.
- Scenario/action-specific event mappings.
- Numerical event assignments or ranges.
- Standardization reference and scale.
- Whether any genuine not-applicable or unresolved-state exception arises.
- Any evidence-schema or validator changes required if such an exception is separately approved.
- Operational outcome mappings for benefit and cost, and how any resource consequences are assigned without double counting.
- Cohort, seed, cycle, evaluation, and other protocol parameters.
- Protocol freeze and separate formal-execution authorization.

No event definition, taxonomy, severity scale, probability model, or numerical parameter is inferred or selected here.

## 9. Relationship to Prior Decisions

This RD-08 decision preserves Researcher Decision Records 02–08 and all earlier approved structural decisions, including:

- Lab 02's descriptive mechanism-characterization purpose.
- The hybrid synthetic delegated-decision environment with procurement-inspired characteristics and bounded claims.
- Fixed scenario risk profiles with their approved provisional interpretation and dual role.
- Policy sensitivity remaining non-operational.
- The three recommendation pathways and recommendation-only delegated authority.
- Precomputed scenario/action potential outcomes and selected-outcome observation, with counterfactual outcomes excluded from feedback.
- The common observation horizon across all three actions.
- Benefit as realized gain within that horizon, subject to its formal decision and operational specification.
- Cost as total resource burden within that horizon.
- The four-channel context state and approved feedback equations and eligibility rules.
- The five experimental conditions and existing condition identifiers.
- The primary endpoint and secondary mechanism hierarchy.
- The exclusion of composite utility.

No prior decision is reopened or revised by implication.

## 10. Implementation and Protocol Status

**Decision status:** RD-08 is resolved conceptually as binary incidence of a defined adverse event within the common observation horizon for a given scenario/action potential outcome. **Implementation status:** unchanged. This record does not define the event itself or approve operational mappings.

This record does not authorize changes to outcome generation, standardization, feedback, evidence schema, or validation; it selects no numerical parameters; and it does not freeze the protocol or authorize formal execution. Any implementation or formal execution requires separate authorization.

Verified repository state immediately before creating this record:

- Branch: `main`
- HEAD: `6d0b089447ffa917bafb9052db77e20a3703bbb2`
- Staged paths: 1,018; staged-content SHA-256: `bace1aaff67a500fa387ceb6618e6e7e96142baf8471e8a81e193413882da222`
- Unstaged tracked change: `.gitignore`; diff SHA-256: `bcdc140e1707253a8bc1c9a00b6c32048e7d6696b184c7fdfb4e289a473a713c`
- Pre-existing untracked files: 37

Final verification must confirm this record is the only added file and that staged content and the `.gitignore` diff remain unchanged. No tests, simulations, formal experiments, or evidence-generation activities are part of this documentation-only task. Nothing is to be staged, committed, pushed, or published.
