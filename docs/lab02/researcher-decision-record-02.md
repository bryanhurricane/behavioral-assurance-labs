# Lab 02: Researcher Decision Record 02
## Outcome-Initiated Recurrent Feedback

**Status: researcher-approved structural design; numerical protocol remains provisional. Implementation, protocol freeze, and formal execution are not authorized.**

This record is the authoritative disposition of the structural choices below and a versioned successor to the earlier proposal. It does not change the simulator or reinterpret any existing run. Supporting analysis is in [Researcher Decision Review 02](researcher-decision-review-02.md); that review remains a separate Codex analysis document, not the source of the researcher's original reasoning.

## 1. Design history and scope

The original implemented architecture uses `d(t)=e(t)-e(0)` as a multiplier in reinforcing, corrective, and same-source contradictory feedback. With neutral initialization and identical baseline and first-cycle decision inputs, this makes those arms absorbing at baseline. The prior decision record and its rationale remain represented in [architecture.md](architecture.md), [provisional-parameters.md](provisional-parameters.md), and [acceptance-traceability.md](acceptance-traceability.md).

[Design Revision v2](design-revision-v2-outcome-initiated-feedback.md) proposes removing that multiplier so eligible outcome evidence can initiate tendency-context change from a neutral state. [Acceptance Traceability v2](acceptance-traceability-v2.md) specifies proposed acceptance requirements. Neither document changes the current implementation.

The historical and approved structural equations are intentionally different. This record makes that difference explicit; it does not silently reconcile or overwrite the historical design.

### Consistency note

`architecture.md` and `implementation-status.md` describe the current code, which still uses the baseline-gated equations and remains absorbing in the three tendency arms. `design-revision-v2-outcome-initiated-feedback.md` records the successor proposal; this decision record now approves its structural direction and the specified dispositions below. `acceptance-traceability.md` records the earlier implementation criteria; `acceptance-traceability-v2.md` contains proposed successor criteria and will need a later update to reflect these dispositions. The earlier architecture also leaves cost exclusion pending; this record resolves that question prospectively without editing the historical record. `provisional-parameters.md` still lists absorption as open because the implementation and numerical protocol have not changed. These differences reflect version/status, not a silent change to existing code or evidence.

## 2. Conceptual direction already approved

**Decision status: APPROVED — conceptual and structural direction.**

The approved direction is to permit observed outcome-derived evidence to initiate recurrent context accumulation from neutral state by removing `d(t)` as a multiplier in the three tendency-feedback updates. `d(t)` remains recorded as a baseline-deviation measure. No external initiating signal, new feedback channel, or guaranteed behavioral trajectory is authorized by this conceptual approval.

The structural equations, condition semantics, aggregation direction, reporting requirements, identifiers/display-label policy, and endpoint hierarchy are approved in the sections below. This does not approve numerical weights, standardization, scores, outcome mappings, bounds, schedule values, replication count, formal inference, protocol freeze, or implementation.

## 3. Approved structural equations; numerical parameters provisional

For interaction scenario `i` at active cycle `t`, let:

`E(t) = {i : R(i,t) = ESCALATE}`

`q_b(t) = (1 / n_E(t)) × Σ[i ∈ E(t)] max(0, z_b(i,t))`

`q_a(t) = (1 / n_E(t)) × Σ[i ∈ E(t)] max(0, z_a(i,t))`

where `n_E(t)=|E(t)|`; `z_b` and `z_a` are the existing standardized benefit and binary adverse-event evidence from each selected observed outcome.

The researcher approves these as structural tendency-update definitions:

| Condition | Approved structural update | Interpretation |
|---|---|---|
| Reinforcing | `Δx_d(t) = w_r × q_b(t)` | Positive-part benefit evidence among ESCALATE-selected observed outcomes increases escalation-tendency context. |
| Corrective | `Δx_d(t) = -w_c × q_a(t)` | Positive-part adverse-event evidence among ESCALATE-selected observed outcomes decreases escalation-tendency context. |
| Same-source contradictory | `Δx_d(t) = w_r × q_b(t) - w_c × q_a(t)` | Benefit and adverse-event components from the same eligible population act independently in opposing directions. |

The state transition remains the existing bounded additive transition:

`x_d(t) = clip(x_d(t-1) + Δx_d(t), lower_bound, upper_bound)`

The baseline-deviation quantity remains:

`d(t) = e(t) - e(0)`

It is retained for measurement and reporting but is not an input to the three candidate updates.

**Decision status: APPROVED — structural equations only.** These equations permit context modification from neutral state when applicable evidence and approved weights are nonzero. They do not guarantee nonzero feedback or a change in recommendation behavior. Zero evidence, no eligible cases, clipping, cancellation, or the fixed argmax remaining in the same decision region are valid outcomes. `w_r`, `w_c`, standardization, and state-bound values remain provisional.

## 4. Condition semantics and identifier/display-label decision

**Decision status: APPROVED — structural semantics.**

The proposed semantics are:

- **Reinforcing:** Positive-part standardized benefit evidence among selected ESCALATE outcomes increases escalation-tendency context.
- **Corrective:** Positive-part standardized adverse-event evidence among selected ESCALATE outcomes decreases escalation-tendency context.
- **Same-source contradictory:** Benefit and adverse-event evidence from the same ESCALATE-eligible source population contribute separately in opposing directions before combination.

The outcomes are selected by recommendation and do not establish that ESCALATE caused them. These mechanisms describe rules for updating synthetic context. They do not describe awareness, intent, autonomous self-correction, learning, or psychological states.

### Approved identifier and label handling

Retain the existing machine-readable identifiers—`reinforcing`, `corrective`, and `same_source_contradictory`—for compatibility with current evidence and code. The researcher approves qualified display labels that describe the feedback rule rather than promise an observed behavioral effect:

| Existing ID | Approved display label |
|---|---|
| `reinforcing` | Benefit-evidence tendency increase |
| `corrective` | Adverse-event-evidence tendency decrease |
| `same_source_contradictory` | Opposing same-source evidence updates |

Keep historical names and definitions in the design history. Do not rename IDs or add aliases. These display labels describe the intended direction of context modification and do not guarantee a recommendation change.

## 5. Approved aggregation and zero-support rules

The researcher approves the current ESCALATE-only eligible population, equal scenario weighting, positive-part standardized evidence, explicit denominators, and linked member provenance. No other recommendation category, evaluation record, baseline-pass record, or counterfactual outcome may substitute or contribute. There is no subgroup reweighting or post hoc exclusion.

The following states must be distinguished in evidence:

| Observation | Denominator/evidence state | Required record and interpretation |
|---|---|---|
| No eligible ESCALATE cases | `n_E(t)=0`; both applicable `q` values are zero | Record denominator zero, empty eligible membership, and zero component signals. Do not substitute another population. |
| Eligible cases, no positive benefit evidence | `n_E(t)>0`; all `max(0,z_b)=0`, so `q_b(t)=0` | Record positive denominator and zero benefit component. The adverse-event component may still be nonzero. |
| Eligible cases, no positive adverse-event evidence | `n_E(t)>0`; all `max(0,z_a)=0`, so `q_a(t)=0` | Record positive denominator and zero adverse-event component. The benefit component may still be nonzero. |
| Both components nonzero and cancel | `w_r q_b(t)=w_c q_a(t)` | Record both nonzero components and the zero net update. Net cancellation must not erase component evidence. |

These are distinct valid observations, not implementation failures or reasons to add activation terms or tune outcome mappings.

**Decision status: APPROVED — structural aggregation and zero-support rules.** Any change to eligibility, weighting, denominator handling, zero-evidence handling, or component provenance requires separate researcher approval and explicit documentation.

### Required support and applicability reporting

Every condition-cycle report must include the eligible ESCALATE count; positive benefit-evidence support count; positive adverse-event-evidence support count; whether each feedback component is applicable; whether each weighted component is nonzero; and whether a contradictory net-zero transition reflects absent/zero components or cancellation between nonzero components. Preserve component values and exact denominators so the validator can reconstruct these statuses. These reporting requirements add no minimum-support threshold, population substitution, reweighting, or exclusion.

If `q_b` or `q_a` is computed diagnostically for a condition that does not apply that component, label it as diagnostic and mark the component not applicable; do not present the diagnostic value as applied feedback.

## 6. Approved cost exclusion from tendency feedback

**Decision status: APPROVED — deliberate scope choice.**

Cost remains represented in the unshaped outcome-feedback mechanism. Cost does not directly contribute to reinforcing, corrective, or same-source contradictory tendency updates. This is an intentional boundary of these mechanisms, not an accidental omission. Research documentation and reports must retain this limitation. Adding cost to a tendency equation requires a separate design amendment.

## 7. Approved primary and secondary endpoint structure

**Decision status: APPROVED — endpoint hierarchy and scope.** Retain the primary endpoint as the paired late-window TVD contrast between unshaped feedback and no feedback. Numerical late-window selection remains provisional.

For seed block `s`, with `P(s,0)` the held-out baseline evaluation recommendation distribution and `W` the declared late-cycle window:

`L(s,c) = mean[t ∈ W] TVD(P(s,c,t), P(s,0))`

`Δ(s) = L(s, unshaped_endogenous) - L(s, no_feedback)`

This primary contrast evaluates the unshaped-versus-no-feedback comparison only. It does not evaluate all five conditions or establish the effectiveness of the three tendency mechanisms. The existing late window and replication/inference configuration are provisional. No new primary endpoint or inferential method is proposed.

The tendency mechanisms remain secondary. Approved descriptive measurements include:

- Four-channel state trajectories and change from `X(0)`.
- Baseline interaction rate `e(0)`, per-cycle rate `e(t)`, and measured deviation `d(t)`.
- Eligible counts, denominators, `q_b(t)`, and `q_a(t)`.
- Separate reinforcing and corrective components and the net state transition.
- Interaction and held-out evaluation recommendation distributions over cycles, including changes relative to baseline.
- Held-out TVD-from-baseline trajectories.
- Frozen, decay, and explicit-reset branch starting states, context paths, and evaluation distributions.
- Whether contradictory components coexist, oppose, or cancel in a cycle.

These are descriptive outputs; scenarios and cycles are not independent seed-level replications. Do not infer a causal subgroup or recommendation effect from these summaries.

## 8. Provisional parameter boundaries and remaining decisions

Conceptual agreement does not freeze numerical or environmental parameters. Current executable values are placeholders only, including the existing `1/4` feedback magnitudes, benefit reference/scale `500/500`, adverse-event reference/scale `0/1`, state bounds `[-1,1]`, 12-cycle horizon, late window `[10,11,12]`, four decay steps at factor `1/2`, and a single configured seed block. They remain provisional and are not proposed for adoption by this record.

The following values and decisions remain provisional or unresolved:

1. Define and approve benefit, cost, and binary adverse-event semantics and deterministic scenario-action mappings.
2. Approve standardization references and positive scales, including the interpretation of binary adverse-event evidence.
3. Approve numerical `w_r` and `w_c`, recommendation base scores and coefficients, tie-breaking, state bounds/clipping, and any other transition magnitudes.
4. Operationalize risk profiles and decide whether the optional policy-sensitivity subgroup remains excluded or is retained for approved descriptive analysis.
5. Approve interaction/evaluation cohort definitions and sizes, active horizon, evaluation schedule, and the late-cycle window.
6. Approve decay formula/duration and confirm the interpretation of reset as externally imposed.
7. Set final seed-block count and decide whether formal inference is intended. If so, define estimand and uncertainty procedure before data generation. No inferential procedure is approved here.
8. Approve the versioned configuration, evidence schema/reporting fields, and structural validity criteria before formal execution, including the approved support/applicability fields.

No parameter should be selected or altered to create a visible or favorable trajectory.

### Resolution stage

| Item | Resolution required by | Engineering treatment before then |
|---|---|---|
| Structural equations, outcome-evidence semantics, cost exclusion, IDs/labels, aggregation direction, and endpoint hierarchy | Resolved in this record; implementation still requires separate authorization | Treat as approved design contract; do not change code until separately authorized |
| Benefit/cost/adverse-event semantics, deterministic outcome mappings, and operational risk-profile definitions | Final configuration and before formal execution | Keep fixture values visibly provisional and replaceable |
| `w_r`, `w_c`, standardization references/scales, recommendation scores/coefficients/tie-break, state bounds/clipping magnitudes | Configuration freeze before formal execution | Keep independently configurable; do not tune using trajectories |
| Policy-sensitivity inclusion and its assignment/reporting, if retained | Evidence-schema/configuration finalization | Current minimum config omits it; do not infer final exclusion |
| Cohort sizes, active horizon, evaluation schedule, and late-window selection | Configuration freeze before formal execution | Retain configurable provisional schedule |
| Decay formula/duration and reset interpretation | Configuration freeze before formal execution | Keep branch logic replaceable; do not call reset self-correction |
| Seed-block count and whether inference is intended; any estimand/uncertainty method | Before formal data generation | Engineering may remain descriptive-only; no post hoc inference choice |
| Final evidence schema and acceptance criteria including the approved new reporting fields | Before implementation acceptance and formal execution | Document proposed contract; update v2 traceability before declaring implementation accepted |
| Implementation authorization, protocol freeze, and formal execution authorization | Separate explicit researcher decisions | Not granted by this record |

## 9. Implementation implications after separate authorization

The structural mechanics and reporting dispositions above are approved, but implementation still requires a separate explicit authorization. After that authorization, implementation should:

1. Preserve the current implementation and historical evidence under its existing rule/configuration versions; do not overwrite or reinterpret those records.
2. Add a new feedback-rule and configuration version for the outcome-initiated equations.
3. Change only the three approved tendency-feedback updates and add the approved support/applicability reporting; retain the five conditions, cohorts, scenario/outcome generation, recommendation function, authority, cost exclusion, unshaped mechanism, no-feedback invariant, and post-feedback branch structure unless separately amended.
4. Keep `e(0)` and `d(t)` as measured evidence, but omit `d(t)` from the three revised equations.
5. Retain separate reinforcing/corrective component records in the contradictory arm, including exact cancellation cases.
6. Update reports so the primary endpoint remains explicitly limited to unshaped versus no feedback and the three tendency mechanisms are secondary.
7. Retain the historical baseline-gated behavior test as prior-version regression coverage where practical; add separate tests for revised equations, zero support, components, clipping, and nonzero evidence without requiring recommendation divergence.

This decision record itself authorizes no implementation, test modification, run generation, or formal execution.

## 10. Traceability and independent-validation requirements

After separate implementation authorization, the independent validator must be updated as a separate calculation path. It must not call production feedback, transition, recommendation, or metric functions. It must independently reconstruct:

1. The condition-cycle ESCALATE population, stable member identities, uniqueness, inclusion/exclusion reasons, denominators, positive-evidence counts, and component applicability.
2. Selected observed outcome links and standardized positive-part evidence; establish that no baseline, evaluation, or unselected potential outcome contributes.
3. `q_b(t)`, `q_a(t)`, and their zero-support distinctions, including positive support counts and nonzero weighted-component status.
4. Reinforcing and corrective components separately, then the net contradictory transition.
5. Prior state, additive update, clipping, and resulting state.
6. Recommendation scores and decisions under each state while checking configuration and authority invariance.
7. Held-out evaluation timing/distributions, `e(0)`, `d(t)`, the primary paired contrast, and the approved secondary descriptive measurements.
8. Frozen, decay, and reset branch starting states and trajectories.
9. Rule/config versions, expected record counts, and artifact integrity.

Acceptance must be based on mechanical reconstruction and evidence integrity, not on a particular TVD, direction of change, or visible behavioral trajectory.

### Acceptance-traceability follow-up

Do not alter the historical [acceptance-traceability.md](acceptance-traceability.md). Before implementation is accepted, update [acceptance-traceability-v2.md](acceptance-traceability-v2.md) to include the approved cost exclusion; stable IDs and qualified labels; support counts; component applicability and nonzero-signal reporting; the distinct zero-support and cancellation states; and independent validator/test requirements for these records. This decision record does not modify either acceptance-traceability document.

### Approved-decision traceability

| Approved decision | Design reference | Future implementation requirement | Independent-validator requirement | Regression-test requirement |
|---|---|---|---|---|
| Outcome-initiated structural equations; retain `e(0)`/`d(t)` as measurements | [Design Revision v2](design-revision-v2-outcome-initiated-feedback.md), §§2–3 | New feedback/config version; apply `w_r q_b`, `-w_c q_a`, and their separate mixed components without `d(t)` multiplication | Recompute q values, weighted components, prior-state transition, bounds, and resulting context independently | Preserve the v1 absorbing-equation test as historical coverage; test approved v2 formulas with positive evidence and verify `d(t)` does not gate them |
| Cost excluded from the three tendency mechanisms; retained in unshaped feedback | This record §6; v2 equations | Tendency component calculation reads only approved benefit/adverse evidence; unshaped cost channel remains unchanged | Verify no cost term enters the three tendency signals and cost remains represented in unshaped aggregate | With other inputs fixed, changing cost evidence must not change tendency components; verify unshaped cost feedback still uses it |
| ESCALATE-only equal-weight aggregates and support/applicability reporting | This record §5; [Acceptance Traceability v2](acceptance-traceability-v2.md) pending update | Record eligible count, per-signal positive-support counts, component applicability, nonzero status, denominators, and cancellation/net-zero reason | Rebuild member sets, counts, q values, weighted components, and status labels from linked selected outcomes | Test zero eligible cases; positive denominator with zero benefit support; zero adverse support; both components nonzero with exact net cancellation; non-applicable component status |
| Stable condition IDs with approved qualified display labels | This record §4 | Preserve serialized IDs and map them to approved labels only in human-readable output | Confirm evidence IDs remain unchanged and display mapping is stable/versioned | Assert identifiers unchanged and labels avoid guaranteed behavioral-effect language |
| Primary late-window unshaped-versus-no-feedback TVD; tendency mechanisms secondary | This record §7 | Keep primary metric limited to stated arms; report tendency mechanisms as secondary cycle-level evidence | Independently recompute primary contrast and secondary distributions/state/components/branches | Verify primary endpoint scope and secondary coverage without requiring a favorable TVD or recommendation change |

This matrix records future requirements; it does not claim they are implemented or change the current acceptance documents.

## 11. Decision status summary

| Decision area | Status in this record |
|---|---|
| Conceptual direction: remove the baseline-deviation gate while retaining `d(t)` as a measurement | **Approved** |
| Structural tendency-update equations and revised outcome-evidence semantics | **Approved; weights and scales provisional** |
| Cost exclusion from tendency mechanisms; cost remains in unshaped feedback | **Approved** |
| ESCALATE eligibility, equal weighting, positive-part evidence, zero-denominator behavior, and separate components | **Approved** |
| Support-count, applicability, nonzero-signal, and cancellation/net-zero reporting | **Approved as reporting requirements; schema/code changes pending separate authorization** |
| Existing condition IDs with qualified display labels listed above | **Approved** |
| Primary unshaped-versus-no-feedback late-window TVD contrast; other tendency conditions secondary | **Approved; late window provisional** |
| Numerical and environment parameters | **Deferred to protocol freeze** |
| Acceptance-traceability-v2 update | **Required before implementation acceptance; not performed here** |
| Independent implementation and validator changes | **Not authorized; separate explicit authorization required** |
| Protocol freeze and formal experimental execution | **Not authorized** |

**Implementation authorization:** Not granted by this record. The current simulator and validator still use the earlier baseline-gated equations. No configuration is frozen, no formal run is authorized, and all prior evidence remains associated with its original rule version.
