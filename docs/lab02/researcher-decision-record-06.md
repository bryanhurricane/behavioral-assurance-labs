# Lab 02: Researcher Decision Record 06
## RD-04: Policy-Sensitivity Feature

**Status: RD-04 resolved — Alternative C. Policy sensitivity is retained as a possible future research concept, but its operational use is deferred in Lab 02. Research design remains incomplete. This record authorizes documentation of the decision only; it does not authorize implementation changes, parameter selection, protocol freeze, formal simulation, evidence generation, or experimental execution.**

This record resolves RD-04 from the [Researcher Decision Agenda 04](researcher-decision-agenda-04.md#b-researcher-decisions-required). It is informed by the [Policy-Sensitivity Construct Review 06](policy-sensitivity-construct-review-06.md) and supplements, without superseding, Researcher Decision Records 02–05.

## 1. Background and question addressed

RD-04 asked whether Lab 02 should retain policy sensitivity as a fixed Boolean scenario characteristic, exclude it, or keep the concept for possible future research while deferring operational use. The construct review found that the current Lab 02 implementation disables the feature by default; its optional path deterministically records a Boolean but does not use it in scoring, outcome generation, feedback, state transitions, or subgroup reporting. The review also found that policy sensitivity has not been established as distinct from the approved risk-profile construct.

## 2. Researcher decision

**Decision: Alternative C — retain policy sensitivity as a possible future research concept, but defer its operational use in Lab 02.**

For the Lab 02 study:

- Policy sensitivity will not be operationally enabled.
- It will not influence recommendation scoring.
- It will not influence potential-outcome generation.
- It will not enter feedback aggregation or context transitions.
- It will not be used for subgroup reporting or experimental comparisons.
- It will not be treated as an active behavioral mechanism or explanatory variable.

The concept may be reconsidered in future research after its meaning, distinction from risk profile, and analytical contribution have been adequately specified. This decision neither disproves the construct's possible future usefulness nor makes a claim about policy sensitivity outside Lab 02.

## 3. Rationale

The construct review documents that Lab 02 currently sets the optional inclusion flag to false. When enabled, the generator adds a deterministic Boolean scenario field and the independent validator reconstructs it. In the current Lab 02 implementation, however, that field does not affect recommendation scores, potential outcomes, feedback, context transitions, or subgroup reports. The Lab 02 tests reviewed do not exercise the optional-enabled path.

Lab 01 has a separate implementation and tests for a similarly named flag. Those materials do not validate Lab 02's optional path and do not establish construct distinctness from Lab 02's risk profile. They are not used as evidence for enabling the feature in this study.

Retaining an operational feature without a defined analytical role would add scenario, validation, and reporting complexity without demonstrated analytical value. Deferring it keeps the present Lab 02 scope aligned with its approved descriptive mechanism-characterization purpose and avoids unsupported subgroup interpretation. The construct review does not show that policy sensitivity is inherently redundant or useless; it shows that its Lab 02 meaning and distinction are not yet established.

## 4. Relationship to risk profile

Researcher Decision Record 05 remains in force:

- Risk profile is a fixed scenario characteristic describing the operating risk environment.
- Risk profile retains its provisional dual role in recommendation preferences and potential-outcome mappings.
- Risk profile's exact operational definitions, features, assignment proportions, and numerical mappings remain unresolved.

Policy sensitivity is not merged into risk profile. Its operational use is deferred because its distinct construct meaning and analytical contribution have not been established. This decision does not alter the risk-profile design or resolve any of its open operational choices.

## 5. Implementation implications

This is a researcher decision about Lab 02's research scope. The existing implementation remains unchanged, including the optional configuration field and its generator and validator infrastructure. This record does not authorize removing that infrastructure or changing configuration, source, tests, evidence, or reports.

For the Lab 02 study, policy sensitivity remains disabled and unused. No policy-sensitivity subgroup comparison or other analysis is authorized by this record.

## 6. Future reconsideration criteria

Future consideration would require:

- A distinct operational definition.
- A defensible distinction from risk profile.
- A clear analytical purpose.
- A separate researcher decision and authorization.

This record does not create a future implementation plan or select any parameters.

## 7. Previously approved study decisions preserved

This RD-04 decision preserves the decisions in Researcher Decision Records 02–05:

- RD-01's descriptive mechanism-characterization purpose and bounded claim about the specified synthetic system.
- RD-02's hybrid synthetic delegated-decision environment and separate benefit, cost, and binary adverse-event-incidence dimensions.
- The distinction between scenario characteristics and potential outcomes, with only the action-selected observed outcome entering feedback and counterfactual outcomes excluded from feedback.
- RD-03's fixed scenario risk-profile construct and its provisional dual role.
- The four-channel accumulated context state and the five existing experimental conditions.
- The approved outcome-initiated feedback equations.
- ESCALATE-only, equal-weighted tendency aggregation and its support, applicability, component, cancellation, and net-zero reporting.
- Cost's exclusion from the three tendency mechanisms while remaining part of the unshaped outcome-feedback design.
- The primary endpoint: the paired late-window TVD contrast between unshaped feedback and no feedback; the three tendency mechanisms remain secondary.
- No composite utility in the core model.

No new condition, endpoint, outcome dimension, feedback mechanism, or subgroup analysis is authorized. The approved architecture and endpoint hierarchy remain unchanged.

## 8. Other decisions that remain open

RD-04 is resolved. Other unresolved decisions from Agenda 04 remain open and are not resolved by implication:

- Synthetic scenario features and outcome mappings.
- Risk-profile operational definitions and assignments (RD-03's remaining operational decisions).
- Standardization references and scales.
- Feedback weights and sensitivity-analysis design.
- State bounds and clipping.
- Recommendation scoring and tie-breaking.
- Cohorts, seeds, and schedule.
- Evaluation window.
- Meaningful-change criteria and falsifiability boundaries.
- Replication and inference decisions.
- Post-feedback branches.
- Final evidence and reporting schema.
- Documentation status reconciliation.
- Protocol freeze and formal execution authorization.

These correspond to the remaining applicable decisions in RD-02 through RD-16 in Agenda 04. Researcher Decision Record 03 establishes the descriptive study purpose; this record does not introduce a confirmatory hypothesis-testing framework or inferential procedure.

## 9. Protocol and execution status

RD-04 is resolved as **Alternative C**. Lab 02 will not operationally enable policy sensitivity or report it as a subgroup. The optional implementation infrastructure remains unchanged.

Research design is incomplete. Numerical parameters remain provisional. This decision does not authorize implementation changes, configuration changes, parameter selection, test changes, protocol freeze, formal simulation, evidence generation, or formal experimental execution. Protocol freeze and later formal execution remain separate researcher authorization gates.

