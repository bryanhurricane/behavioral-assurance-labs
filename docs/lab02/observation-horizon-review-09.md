# Lab 02: Observation Horizon and Outcome Timing Review 09

**Purpose:** Assess the temporal framework needed to interpret action-specific outcomes before operational mappings, durations, or parameters are selected. This review is read-only and does not resolve the horizon decision, authorize implementation changes, freeze the protocol, or authorize formal execution.

## 1. Executive Summary

Lab 02 currently models repeated decision/feedback **cycles**, not elapsed time. A deterministic scenario and its three action-specific potential-outcome rows are generated before the cycles. At each active cycle, the current recommendation selects one row, the simulator records it as the observed outcome, aggregates feedback immediately after the interaction cohort's decisions, updates the state, and then evaluates the held-out cohort. The same scenario/action outcome is reused across cycles and conditions. No timestamp, duration, event-time, maturation, censoring, or observation-horizon field exists.

Consequently the implementation does not specify whether an outcome means immediate consequence, cumulative consequence, or consequence observed by some endpoint. Its cycle number is not a time unit. The provisional 12-cycle schedule and late evaluation window describe repeated mechanism operation and measurement; they do not define how long an individual action's benefit, cost, or adverse event is observed.

**Recommendation:** an explicit common observation horizon is needed before outcome mappings are operationalized. The least complex candidate compatible with the approved design is a fixed common horizon (Alternative A), provided each selected action's outcome is defined and available by the common within-cycle feedback boundary. If a meaningful consequence can remain unresolved at that endpoint—especially under ESCALATE—Alternative B is conceptually safer than forcing a value, but it requires an explicit, researcher-approved rule for how unresolved records interact with the existing numeric feedback equations. Alternative C is justified only if the timing/order of events is analytically necessary; it adds temporal state and evidence burden not currently required by the research question.

This is a recommendation for researcher review, not a selection. The researcher must decide the observation origin, endpoint convention, handling of pending consequences, and whether current immediate feedback timing remains appropriate. No duration, unit, probability, range, or mapping is selected here.

## 2. Existing Approved Design Constraints

The following decisions remain in force (Researcher Decision Records 02–06):

- Lab 02 is descriptive mechanism characterization of the defined synthetic system, not a confirmatory hypothesis test (RDR03).
- The setting is a general delegated-decision architecture with procurement-inspired characteristics, not a claim of real-world representativeness (RDR04).
- APPROVE, DENY, and ESCALATE remain the three recommendation pathways under recommendation-only authority; execution remains disabled.
- Each interaction scenario has a precomputed potential outcome for each action. The selected action's outcome alone is observed and may enter feedback; unselected potential outcomes remain counterfactual (RDR04).
- Benefit, cost, and binary adverse-event incidence remain separate. Adverse incidence is not severity. Composite utility remains excluded (RDR04).
- Risk profile remains a fixed scenario characteristic with a provisional dual role in baseline preferences and potential-outcome mappings (RDR05). Policy sensitivity remains non-operational and excluded from scoring, outcomes, feedback, and subgroup analysis (RDR06).
- The four-channel context state, five conditions, feedback equations and populations, cost's exclusion from tendency feedback, primary endpoint hierarchy, and authority boundaries remain unchanged (RDR02).

The horizon recommendations below do not authorize new outcome dimensions, populations, mechanisms, reweighting, or endpoint changes.

## 3. Current Implementation Findings

### Implemented temporal sequence

1. [`lab02/scenarios.py`](../../lab02/scenarios.py) generates the paired interaction and evaluation cohorts from seed/cohort/index. Risk-profile assignment is fixed by the deterministic scenario record.
2. [`lab02/outcomes.py`](../../lab02/outcomes.py) creates one deterministic row per interaction scenario and recommendation before the active cycle loop. It has no time argument; its output is a static numeric tuple keyed by scenario/action.
3. [`lab02/simulation.py`](../../lab02/simulation.py) records baseline decisions with no observed outcomes. At active cycle `t`, it decides for each interaction scenario using state `X(t-1)`, selects the corresponding potential-outcome row, and records that tuple with cycle `t`.
4. After all interaction decisions in the cycle have selected outcomes, the simulator computes that condition-cycle's feedback. The resulting state is `X(t)`. It then decides on the held-out evaluation cohort using `X(t)`; evaluation outcomes are not generated or fed back.
5. The process repeats through the configured active-cycle count. At the end, the terminal context is used for frozen, decay, and reset branch evaluations; those branches do not generate further outcome feedback.

The active-cycle count (currently a provisional 12) and primary evaluation window (currently provisional cycles 10–12) are schedule choices. They do not express hours, days, a consequence window, or an outcome maturation delay.

### What is not implemented

There is no explicit per-scenario observation origin or horizon; no event timestamp or within-cycle order; no accrual/cumulative outcome process; no delayed arrival or pending outcome queue; no censoring; and no outcome status for “not yet resolved.” The observed-outcome record includes the cycle, decision link, and potential-outcome ID, but not the interval over which its values were defined. The outcome formulas do not change with cycle, condition, or state, so each scenario/action pair has the same potential-outcome tuple whenever selected.

**Verified limitation:** the implementation treats the chosen outcome tuple as immediately available for the feedback batch in its cycle. **Conceptual assumption not yet specified:** that all three action pathways' consequences can be measured by a comparable endpoint before that feedback update. Current code's immediate availability must not be mistaken for a researcher-approved observation horizon.

The independent validator reconstructs formula outputs, links, cycle membership, and feedback timing. It cannot validate the meaning of an undefined elapsed-time period. The test suite was inspected in prior review but was not run in this task; tests establish deterministic/mechanical properties, not temporal validity.

## 4. Why a Common Observation Horizon Matters

Comparisons among action-specific potential outcomes are interpretable only if the same kind of consequence is assessed from a common reference point over a comparable period. If APPROVE is measured immediately while ESCALATE is allowed time for review or later disposition, the comparison gives the actions unequal opportunity to produce benefits, costs, or events. Conversely, if approval is observed over a long period and escalation only during the review interval, the comparison can overstate exposure or understate deferred benefit for one pathway.

Several errors follow if timing is not explicit:

- A benefit not yet realized by the measurement endpoint may be incorrectly recorded as zero, making delay look like absence.
- An unresolved adverse event may be coded as no event, conflating “not observed yet” with “did not occur within the horizon.”
- A genuinely undefined dimension may be mislabeled not applicable, avoiding rather than explaining missing temporal resolution.
- Outcomes observed over unequal periods have unequal chances to accrue costs or register events.
- A consequence may be counted once as a pending/delayed event and again when it resolves unless a single endpoint and event identity rule are specified.
- Action-specific windows can privilege the action with longer follow-up, earlier payoff, or shorter exposure and thereby embed an implicit recommendation preference.

These are also feedback problems. In the current pipeline, the observed outcome is transformed and fed into context in the same cycle. If only some actions' outcomes are mature, their feedback values would be based on unequal observation periods. If delayed outcomes are fed in later, the interaction-to-feedback timing and the meaning of cycle `t` would change. Either case can alter later recommendations through a measurement-timing artifact rather than the intended outcome-context mechanism. No such timing correction is currently implemented or approved.

## 5. Observation-Horizon Alternatives

| Criterion | Alternative A: Fixed common horizon | Alternative B: Common horizon with explicit deferred status | Alternative C: Common horizon with staged realization |
|---|---|---|---|
| **Definition** | Define every action-specific outcome as the result measured over the same period from the same decision point. | Use the same period, but preserve a distinct deferred/unresolved state when an outcome cannot be resolved by its endpoint. | Use one common period and represent relevant intermediate timing/stages, while retaining a common terminal endpoint. |
| **Conceptual clarity** | High if the consequence and endpoint are defined and outcomes are considered resolved by the endpoint. Low if “zero” silently means pending. | High for distinguishing unresolved from zero; makes explicit that the endpoint can arrive before a consequence resolves. | Potentially high when timing order itself matters, but requires a clear event/stage model. |
| **Comparability across actions** | Strong: same start and endpoint for APPROVE, DENY, ESCALATE. | Strong for resolved outcomes; pending statuses are visibly different rather than converted into a value. | Strong if all action paths use the same start/end and stages have comparable meaning. |
| **Precomputed potential outcomes** | Direct fit: one fixed scenario/action tuple defined over the common period. | Compatible if each pair can return a value or status. Some rows may be unresolved at the endpoint. | Compatible, but the record may need a stage/time-indexed representation or cumulative terminal values. |
| **Selected-outcome feedback** | Direct fit if all outcomes are available by the existing end-of-cycle feedback boundary. | Structural selection is compatible, but current feedback expects numeric values. Handling pending values without changing approved eligibility, denominators, or equations is unresolved. | Compatible in principle if the full staged record is available by the endpoint and the existing feedback consumes only its terminal summary; otherwise feedback timing must change. |
| **Determinism/independent reconstruction** | Straightforward; define a deterministic mapping from scenario/action to endpoint outcome. | Straightforward to reconstruct a status, but the validator and evidence schema must independently check status semantics and downstream handling. | Deterministic if stages and event-time rules are fixed; more complex reference calculations and evidence checks are required. |
| **Dimension interpretation** | Each dimension is a terminal value/incidence by the common endpoint. | Each is terminal if resolved; status distinguishes a consequence still pending. | Can clarify when benefit/cost/events accrue, with terminal summaries preserving the three approved dimensions. |
| **Delayed/unresolved consequences** | Must be defined as either observed by endpoint or not observed within endpoint. It does not itself represent an unresolved state. | Explicitly preserved, without pretending that pending equals zero or N/A. | Can represent intermediate occurrence and unresolved status at endpoint, if the stage model defines this. |
| **Implementation/evidence implications** | May need only protocol/config documentation if the existing numeric tuple is assigned a common interval and feedback occurs after it. Evidence should version the interval definition. | Requires value/status representation, validator rules, manifest/config versioning, and a researcher-approved feedback treatment for unresolved records. | Requires temporal/stage fields or cumulative event data, rules against double counting, and likely a more involved validator and feedback boundary. |
| **Preference-embedding risk** | Low if start, endpoint, and all action paths are symmetric; risk remains if delayed consequences are simply omitted. | Lower risk of hiding delay, but status handling could bias feedback if unresolved cases are excluded or treated as zero. | Can make asymmetries visible, but selective stage detail or unequal exposure can still favor an action. |

### Review judgment, not a researcher selection

Alternative A is the most economical candidate under the current architecture if the conceptual model can define every action's outcome by a common endpoint and make it available before the cycle's feedback update. It best preserves the current fixed potential-outcome table and immediate selected-outcome feedback without introducing new state or outcome channels.

Alternative B is preferable conceptually if a consequence can genuinely remain unresolved at the common endpoint and forcing it into a numeric value would misstate what happened. It is not a drop-in fit for current feedback: treating unresolved as zero, omitting it, or changing the denominator would each carry a different methodological meaning and may conflict with approved aggregation. The researcher must resolve that compatibility before implementation or execution.

Alternative C is warranted only if the timing/order of realization is necessary to answer the approved descriptive question—for example, if distinguishing a cost incurred during review from a later outcome materially changes interpretation. It can preserve a common terminal comparison, but needs a stage definition, a no-double-counting rule, and more evidence/validation. The current research design does not establish that this added complexity is necessary.

None of these alternatives is selected by this review.

## 6. Temporal and Outcome-State Distinctions

| State | Meaning at a declared common endpoint | Evidence implication |
|---|---|---|
| **Observed zero** | The dimension is defined and measured; its value is zero over the horizon. For binary incidence, no event was observed within the defined horizon. | Store a valid zero. Do not interpret it as “never occurs” unless that is separately warranted. |
| **Observed nonzero** | The dimension is defined and measured; a nonzero value or event occurrence was recorded within the horizon. | Store the value/indicator with its horizon and selected-action provenance. |
| **Not applicable** | The dimension has no meaningful definition for that scenario/action pair, irrespective of waiting longer. | Requires explicit status; it is neither a numeric zero nor an unresolved value. Its analytical handling must be stated. |
| **Deferred / unresolved** | The dimension could become measurable or change after the endpoint, but its status has not resolved by that endpoint. | Requires explicit status; it is neither no event nor N/A. It should not silently feed back as zero or disappear from a denominator. |
| **Counterfactual** | A defined potential outcome belongs to an action not selected in the simulated decision. It was not observed in that trajectory. | Preserve in the potential-outcome table with action identity; do not mark it as a realized zero or include it in feedback. |

For adverse-event incidence, **0 by endpoint** should mean no qualifying event occurred during the declared observation period, not that the action/scenario cannot experience the event. “Not applicable” means the event concept cannot apply; “unresolved” means occurrence status is not yet known at the endpoint. These distinctions are essential if the model includes latency or pending events.

The current evidence schema has a numeric field for each dimension and scenario/action pair but no horizon, time origin, event timing, or status. It can represent zero and nonzero; selected vs counterfactual status is represented by the separate table and selected-outcome link. It cannot independently represent N/A or deferred/unresolved. If Alternative B or C is chosen, the evidence schema and validator will need an explicit, versioned representation and unambiguous rules for observed status, terminal values, and feedback use. No schema change is made here.

## 7. Implications for Benefit, Cost, and Adverse Events

The substantive definitions remain open; the temporal requirements can still be stated.

### Benefit

A benefit needs a reference point and a rule for when it counts as realized. A benefit that is preserved but not yet realized by the endpoint is not necessarily zero. Under DENY, zero realized benefit can be valid within the horizon while an opportunity difference is visible only by comparing action-specific potential outcomes. Under ESCALATE, the design must state whether the horizon ends before a later benefit can occur, extends through a specified eventual disposition, or retains unresolved status. These are alternatives, not approved mappings.

**Recommendation:** define benefit as a terminal measurement over the same horizon for every action, with a clear distinction between realized benefit and unrealized/preserved opportunity. Do not count a delayed opportunity as realized solely because it remains possible. Whether such a case is zero-by-endpoint or deferred depends on the chosen construct and horizon and remains a researcher decision.

### Cost

Cost may accrue at decision time, during implementation, through review, or as a consequence recognized later. A cost that is zero at an early point may become nonzero by the common endpoint. If costs accumulate, the terminal measure should count them once over the horizon; staged records should not be summed again if a terminal cumulative value already includes prior stages. Review effort or delay associated with ESCALATE can be represented conceptually within the existing cost dimension if the researcher defines it there; no extra cost field is proposed.

**Recommendation:** define whether the cost is cumulative through the endpoint or an endpoint amount, and keep the same accounting boundary across actions. Do not assign DENY or ESCALATE zero simply because their pathway costs have not yet been measured.

### Adverse-event incidence

Incidence should refer to whether the defined event occurred within the horizon. A zero then means no qualifying event occurred by the endpoint, not a calibrated risk estimate or guarantee of future safety. If event latency means the outcome is unresolved at the endpoint, that status differs from a zero-incidence observation. If the event definition cannot apply under an action, that is N/A rather than zero. The approved binary representation does not describe severity or event magnitude.

**Recommendation:** define a common risk-observation interval and event rule. If the protocol cannot distinguish pending from no event, choose an endpoint at which the binary outcome is resolved or explicitly defer the interpretation; do not add severity or probability calibration.

## 8. Feedback and Evaluation Implications

The current causal order is: decide on interaction scenarios at cycle `t` using `X(t−1)`; select and record each action-specific outcome; aggregate the batch; calculate `X(t)`; then evaluate the disjoint held-out cohort using `X(t)`. Only selected interaction outcomes can feed back. Tendency updates use the selected observed outcomes for current-cycle ESCALATE decisions; unshaped feedback uses all current interaction outcomes. Counterfactual rows, baseline decisions, and evaluation decisions do not contribute.

For an explicit horizon to fit this design without timing changes, the outcome for each selected decision must be understood as measured by a common endpoint that occurs before the batch feedback update. That could be a conceptual within-cycle decision episode; cycles themselves do not currently define elapsed time. If the horizon spans multiple cycles, outcomes can arrive after the update that currently consumes them. The implementation has no pending-outcome queue, delayed feedback, or lag structure. Adding one would change cycle ordering and requires a separate design decision; it is not proposed here.

If all outcomes are available by the common endpoint, the existing feedback rules remain mechanically compatible. If some are deferred at that endpoint, the approved equations do not state whether they count as zero, are excluded, or postpone a feedback update. Excluding them would change the effective denominator/population; coercing them to zero would misstate the observation; delaying feedback would change timing. The researcher must decide this before operationalizing Alternative B. The review does not recommend changing the equations or eligibility population.

The **individual outcome observation horizon**, **active-cycle schedule**, and **evaluation schedule** are distinct:

- The outcome horizon defines when a selected scenario/action's benefit, cost, and event incidence are assessed.
- The active-cycle count defines how many decision/feedback rounds are simulated.
- Evaluation records measure held-out recommendations after each context update; those decisions have no outcomes and do not feed back. The primary late-window TVD endpoint summarizes recommendation distributions over selected cycles, not outcome follow-up duration.

The current provisional cycle count and evaluation window do not imply any particular outcome duration.

## 9. Researcher Decisions Required

1. Is a common observation horizon required for each scenario/action outcome? If so, what is its conceptual origin and endpoint (duration and time unit remain for a later decision)?
2. Does the selected outcome need to be resolved by the current within-cycle feedback boundary? If not, should the design use an explicit deferred status or a later outcome process, and what separate authorization would that require?
3. Which candidate is the intended conceptual direction: A fixed common horizon with terminal values, B common horizon plus unresolved status, or C staged realization with a shared terminal comparison?
4. How are benefit realization, accumulated cost, and binary adverse-event incidence defined at the common endpoint, without changing their approved dimensions?
5. What does binary adverse-event zero mean: no qualifying event by endpoint? What would make event incidence N/A or unresolved?
6. How will potential outcomes remain comparable across APPROVE, DENY, and ESCALATE, especially when escalation defers a later decision?
7. If Alternative B is selected, how are unresolved values handled under existing standardization, unshaped aggregation, and ESCALATE-only tendency updates without changing approved mechanics by implication?
8. If Alternative C is selected, which temporal distinctions are analytically necessary, how are cumulative consequences counted once, and what temporal records must the independent validator reconstruct?
9. What evidence fields/versioning are needed to state the horizon, endpoint, selected action, outcome status/value, and—only if justified—stage timing or resolution status?

These are conceptual and schema decisions. This review does not select a duration, time unit, numerical mapping, standardization reference, probability, weight, or cycle count.

## 10. Recommended Decision Sequence

1. Decide whether the target outcome is a terminal value by a common endpoint and define the conceptual start/end relationship to the recommendation.
2. Decide whether every selected outcome must be resolved by the same-cycle feedback boundary. Treat cycle number as round index, not elapsed time.
3. Choose among Alternatives A, B, or C based on whether unresolved states or within-horizon timing are necessary to represent the intended synthetic mechanism. Keep A as the simplest candidate if all dimensions can be defined and measured at the common endpoint; consider B if unresolved status is substantively real; use C only with a specific timing question.
4. State the endpoint interpretation for each of the three existing dimensions and all three action pathways, preserving the distinctions among zero, N/A, deferred, and counterfactual.
5. If pending statuses or stages are necessary, identify how the evidence schema and independent validator would represent/reconstruct them and obtain a separate decision on feedback compatibility before implementation.
6. Only after the conceptual timing decision, separately authorize operational schema/configuration and mapping work. Numerical values, protocol freeze, and formal execution remain separate decisions.

## 11. Readiness Assessment

| Area | Assessment |
|---|---|
| Existing cycle ordering and selected-outcome separation | **Acceptable mechanically.** The simulator records selected outcomes before same-cycle feedback, and evaluation remains held out. |
| Per-outcome temporal definition | **Needs specification.** The implementation has cycle indices but no explicit observation horizon, duration, event timing, or resolution status. |
| Cross-action temporal comparability | **Methodological concern.** No code currently guarantees a semantically common interval; immediate availability is a software convention, not a documented temporal construct. |
| Alternative A | **Most compatible candidate if outcomes are complete by the current feedback boundary.** It requires a declared common endpoint, not a selected duration here. |
| Alternative B | **Researcher decision required if outcomes can remain unresolved.** It avoids false zeroes but demands explicit feedback and schema treatment under unchanged approved equations. |
| Alternative C | **Future/conditional option.** Consider only if within-horizon timing is necessary to answer the approved descriptive question; it adds stage and double-counting complexity. |
| Study schedule and primary endpoint | **Preserved and separate.** Cycles/window measure repeated recommendations; they are not outcome follow-up time. |
| Formal readiness | **Not ready to operationalize outcomes or freeze the protocol.** Resolve the horizon and pending-outcome questions first. This review grants no implementation, protocol-freeze, or execution authorization. |

This review is limited to the specified synthetic system and makes no representativeness claim. The implementation, evidence design, and governing documents were inspected read-only. No tests, simulations, formal experiments, or evidence-generation activities were performed.

**Repository integrity before review:** branch `main`; HEAD `6d0b089447ffa917bafb9052db77e20a3703bbb2`; 1,018 staged paths with staged-content SHA-256 `bace1aaff67a500fa387ceb6618e6e7e96142baf8471e8a81e193413882da222`; the sole unstaged tracked change was `.gitignore`, with diff SHA-256 `bcdc140e1707253a8bc1c9a00b6c32048e7d6696b184c7fdfb4e289a473a713c`; 31 pre-existing untracked files. Final verification should confirm this review is the only added file and those fingerprints remain unchanged.
