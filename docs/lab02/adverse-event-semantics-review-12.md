# Lab 02: Adverse-Event Semantics Review 12

**Scope:** Focused, read-only conceptual review of Lab 02's existing binary `adverse_event` outcome. This review does not change the implementation, resolve operational mappings, or authorize protocol freeze or formal execution.

## 1. Review Scope

This review assesses whether the existing binary adverse-event dimension can have a defensible, interpretable meaning across APPROVE, DENY, and ESCALATE under Lab 02's approved design. It considers the current deterministic generator, selected-outcome path, standardization and feedback, evidence representation, independent validator, and governing researcher decisions.

The relevant approved constraints are preserved: Lab 02 is descriptive mechanism characterization of a defined synthetic system (RDR03); the environment is a general delegated-decision architecture with procurement-inspired characteristics and no real-world representativeness claim (RDR04); scenarios have precomputed potential outcomes for the three recommendations, and only the selected action's outcome becomes observed and may enter feedback (RDR04); benefit, cost, and binary adverse-event incidence remain separate; no severity, composite utility, or net-risk score is added (RDR04); risk profile remains fixed with its provisional dual role (RDR05); policy sensitivity remains non-operational (RDR06); the common observation horizon applies to all three actions and Alternative C is not adopted (RDR07); and cost is total resource burden within that horizon (RDR08). The four-channel state, feedback equations and eligibility, authority boundaries, and endpoint hierarchy are unchanged (RDR02).

## 2. Current Implementation

### Outcome generation

[`lab02/outcomes.py`](../../lab02/outcomes.py) computes the current adverse-event field as:

```text
int((scenario_index × adverse_index_multiplier
   + risk_profile_index × adverse_profile_multiplier
   + recommendation_index × adverse_recommendation_multiplier)
   mod adverse_modulus == 0)
```

The provisional configuration sets the index multiplier to 1, the profile multiplier to 2, the recommendation multiplier to 1, and the modulus to 5. With the recommendation ordering APPROVE, DENY, ESCALATE, this yields a deterministic 0 or 1 for every interaction-scenario/action pair. It is calculated from scenario index, risk-profile index, and recommendation index. It does not use policy sensitivity, a modeled event description, event time, event severity, or a stochastic draw. The modular rule is a plumbing fixture; it is not an empirical event model or calibrated probability.

### Selection and representation

The simulator precomputes one potential-outcome row per interaction scenario and recommendation. At each active cycle it copies the row matching the selected recommendation into `observed_outcomes.jsonl`, links it to the decision and potential-outcome IDs, and then computes feedback. Rows for unselected recommendations remain in `potential_outcomes.jsonl`; they are not passed to feedback. Evaluation-cohort decisions do not receive observed outcomes.

The scenario/action event bit is reused across conditions and cycles. Each repeated selection creates an observed-outcome record carrying the same potential-outcome value for that scenario/action. The model has no event identity, occurrence count, event-time, or history field. Therefore, the code does not describe a developing event process or distinguish separate real-world occurrences. Any interpretation must fit the existing fixed deterministic scenario/action outcome table and must not imply a measured event count over the whole experiment.

The evidence field is numeric and binary. It has no event definition, horizon metadata, N/A status, or unresolved status. The common horizon is approved conceptually (RDR07), but it is not operationally encoded in the current outcome record.

### Standardization and feedback

[`lab02/feedback.py`](../../lab02/feedback.py) standardizes the provisional event value as `z_a = (adverse_event - 0) / 1`, so the current standardized value remains 0 or 1. For unshaped feedback, the signed event mean is calculated over the full interaction cohort. For tendency feedback, `q_a` is the equal-weighted mean of `max(0, z_a)` among scenarios whose selected current-cycle recommendation is ESCALATE; the denominator is the ESCALATE-eligible count. With this binary standardization, `q_a` is the proportion of those selected ESCALATE outcomes whose event flag is 1. Corrective feedback applies `-w_c × q_a`; the contradictory condition records this component separately alongside the opposing benefit component.

This is a deterministic, recommendation-selected synthetic signal. It is not an estimated event probability, causal effect of ESCALATE, event severity, or population incidence estimate. Changes in `q_a` can reflect a changed ESCALATE-selected set or its action-selected potential outcomes.

### Independent validation

[`lab02/validation.py`](../../lab02/validation.py) independently reconstructs the binary formula for every interaction scenario/action pair, checks the complete potential-outcome table, verifies that each observed outcome matches the selected recommendation, and reconstructs standardized values, positive-event support, `q_a`, and feedback. This supports mechanical reconstruction and counterfactual integrity; it does not establish that the event has a valid conceptual definition. No tests, simulations, experiments, or evidence generation were run for this review.

## 3. Conceptual Interpretation

The existing field is best interpreted as **binary incidence of a defined adverse event within the common observation horizon**:

- `1`: the specified event occurred within the horizon for that scenario/action potential outcome.
- `0`: the specified event did not occur within the horizon for that outcome.

This interpretation requires the researcher to define what event counts and the horizon's operational boundary in later authorized work. A zero means no qualifying event during that period; it does not assert that an event could never occur, that the action is generally safe, or that no resource burden occurred. A one records occurrence, not severity, magnitude, number of events, or a calibrated likelihood.

The definition is independent of cost. Under RDR08, cost records total resource burden within the common horizon. Resource consequences of an adverse event may fall within cost's declared accounting boundary and be counted there once; the binary event indicator itself is not a cost value.

**Assessment — Needs specification:** the binary construct is conceptually coherent for this bounded synthetic study, but the current code does not name or operationally define the event. Without that definition, the field name alone is not sufficient for substantive interpretation.

## 4. Binary Outcome Semantics

The recommended semantics are:

| Value/state | Meaning under the proposed interpretation | Distinction |
|---|---|---|
| `1` | A qualifying adverse event occurred within the common observation horizon. | Occurrence only; no severity or event count. |
| `0` | The event definition applies and no qualifying event occurred within the horizon. | A valid observed absence within the horizon, not “never,” N/A, missing, or unresolved. |
| Not applicable | The event construct does not meaningfully apply to that scenario/action combination. | Not equivalent to zero; requires explicit researcher decision and eventual status representation. |
| Unresolved/deferred | Whether an event occurred cannot be resolved by the common horizon. | Not equivalent to zero or N/A; return to researcher under RDR07 before implementation/evidence changes. |
| Counterfactual | The potential event outcome belongs to an action not selected in the simulated trajectory. | Remains in the potential-outcome table; it is not an observed 0 or 1 for that trajectory. |

Binary incidence is sufficient for Lab 02's existing mechanism-characterization question if the goal is to examine how a positive/negative event-incidence signal enters the approved feedback rules. It deliberately cannot distinguish event type or severity. Those limitations must bound interpretation; they do not justify adding categories or dimensions within this study.

**Assessment — Acceptable with a defined event:** the binary form is proportionate to the existing model and feedback mechanism. **Methodological concern:** current formula values have no event semantics, and its deterministic pattern cannot support probability language.

## 5. Action-Pathway Applicability

The same event construct should be assessed for APPROVE, DENY, and ESCALATE potential outcomes over the common horizon. Applying one common definition does not mean the event is equally likely, must occur, or must be possible under every action.

- **APPROVE:** an event may occur within the horizon under the synthetic pathway, but approval does not imply that it occurs.
- **DENY:** an event may occur if the defined event can arise from the underlying scenario or denial pathway. Denial does not automatically imply zero incidence or protection.
- **ESCALATE:** an event may occur during the defined horizon if the event definition allows it; escalation does not guarantee safety or an event-free result. No review process or duration is modeled by this review.

**Recommendation:** make the event concept applicable to all three action alternatives by default and define a 0/1 potential outcome for each scenario/action pair. If a genuine scenario/action pair has no meaningful applicability, that must be returned to the researcher rather than represented as 0. If event status is unresolved at the horizon, RDR07's conditional Alternative B process applies. The current numeric schema cannot encode either exception explicitly.

**Interpretive caution:** an event value under an action is an output of the configured synthetic potential-outcome rule. Observing a selected ESCALATE value of 1 does not show that escalation caused the event. The design's selected-outcome rule and fixed outcome mapping do not establish causal attribution.

## 6. Relationship to Cost

RDR08 defines cost as total resource burden incurred by the scenario/action pathway within the common observation horizon. Keep these constructs separate:

- Adverse-event incidence records whether the defined event occurred.
- Cost records resource burden within the declared accounting boundary.
- An event may cause resource use that is included in cost if it falls within that boundary; the event bit remains separately recorded.
- An event need not have the same resource consequence in each scenario, and an event value of 1 does not itself specify any cost amount.
- Resource burden may occur without an adverse event; cost does not imply incidence.
- Avoid counting the event itself as cost or duplicating the same resource consequence. The cost mapping, not the binary event indicator, determines resource burden.

This preserves the no-composite-utility rule: the model does not convert event incidence and cost into a common net-risk score or use one as a substitute for the other. Cost's approved inclusion in unshaped feedback and exclusion from tendency updates remain unchanged.

## 7. Potential-Outcome and Feedback Implications

The potential-outcome structure preserves the distinction between selected and unselected outcomes mechanically. The validator independently regenerates the scenario/action event values and verifies the decision-to-observed-outcome link. Only the selected event value enters the observed interaction record. Counterfactual values for other recommendations do not enter feedback or state transitions.

For the tendency mechanisms, positive-part standardized adverse-event evidence remains interpretable under the proposed incidence definition: with the current reference 0 and scale 1, it equals the binary incidence indicator. Thus `q_a` is the equal-weighted selected-event incidence fraction among current-cycle ESCALATE decisions. The corrective rule decreases tendency context by its configured weight times that fraction; the contradictory rule preserves it as a separate component. This interpretation is conditional on the event definition applying and being resolved within the common horizon.

Two limits remain:

1. **Selection is not causation.** The ESCALATE-eligible population is selected by the current recommendation rule and can change across cycles. `q_a` is not a causal effect of ESCALATE.
2. **Repeated fixed outcome value:** the same scenario/action bit is reused across cycles. If interpreted as a per-decision-episode incidence, it is a repeated deterministic assignment for otherwise identical episodes, not a new independent event draw. If interpreted as one event over the full experiment, repeated observed records could make it appear counted more than once. The researcher must keep interpretation consistent with the existing per-scenario/action table and not describe it as a cumulative event history.

The second limit is an interpretive specification requirement, not authorization to change the potential-outcome design, feedback equation, or cycle structure.

## 8. Researcher Decisions Required

1. What single adverse event, or event criterion, does the binary indicator represent in the synthetic delegated-decision environment?
2. Does `1` mean at least one qualifying occurrence within the common horizon, and does `0` mean no occurrence within that same period? The review recommends this interpretation, but it must be formally adopted.
3. Is the same event definition applicable to all three actions and all scenario profiles? Are any genuine N/A cases possible?
4. Can every event status be resolved by the common horizon? If not, return to the researcher under RDR07; do not encode unresolved as zero or N/A.
5. How should the fixed scenario/action event assignment reused each cycle be described so that it is not mistaken for an event history, independent repeat, or repeated event count?
6. How will the binary event definition remain separate from cost, including any resource consequences included under RDR08's accounting boundary?
7. What operational mapping and numerical rule will eventually instantiate event incidence? This remains open and must not be chosen from desired feedback trajectories.
8. Does any later evidence-schema decision need to represent genuine N/A or unresolved states? The current schema has only a numeric 0/1 value and action-selection links.

No event probability, action-specific probability, numerical mapping, or new outcome dimension is selected here.

## 9. Recommendation

For researcher consideration, define the existing field as **whether a single, specified adverse event occurs within the common observation horizon for a given scenario/action potential outcome**. A value of 1 records occurrence; 0 records no occurrence within that horizon when the event construct applies and status is resolved. Apply the same event definition across APPROVE, DENY, and ESCALATE, while allowing action-specific outcomes to differ and avoiding assumptions that denial is protective or escalation is safe. Treat true N/A or unresolved cases as separate researcher decisions, never numeric zero.

Keep incidence separate from cost. Record any in-boundary resource consequence through the approved total-cost dimension without converting the event indicator into cost or double-counting. Preserve the selected-outcome-only feedback path. Under the current binary standardization, the corrective/contradictory signal is the proportion of selected ESCALATE outcomes with the event flag set; it remains a descriptive, policy-conditioned signal, not a causal effect or calibrated probability.

This recommendation assumes one event concept is adequate for the bounded mechanism-characterization study. It does not define that event, select a mapping, resolve cost accounting details, add severity/categories, or alter the approved design.

## 10. Readiness Assessment

| Area | Assessment |
|---|---|
| Binary form for the bounded study | **Acceptable** as a simple event-incidence signal, provided the event is defined and claims remain bounded. |
| Event construct and horizon implementation | **Needs specification.** The formula and evidence have no event definition or operational horizon field. |
| Applicability across actions | **Researcher decision required.** Use one common event definition by default; genuine N/A must not be encoded as zero. |
| Zero, unresolved, and counterfactual distinctions | **Methodological concern.** Numeric 0/1 is sufficient only for resolved applicable outcomes; unresolved/N/A are not encoded. Selected vs counterfactual is mechanically preserved through record separation and links. |
| Cost relationship | **Acceptable boundary.** Incidence and total resource burden remain distinct; in-boundary resource consequences may appear in cost once. |
| Independent validation | **Acceptable mechanically.** The validator independently reconstructs the formula and selected outcome; it cannot validate semantic appropriateness. |
| Repeated-cycle interpretation | **Needs specification.** A scenario/action event bit is reused each cycle; describe it consistently as a fixed synthetic potential outcome, not an event history or new independent draw. |
| Lab 02 scope | **Ready for researcher decision on meaning only.** This review does not authorize mapping changes, protocol freeze, or execution. |

Future research on severity, event categories, stochastic incidence, or external validity is outside Lab 02 and is not proposed as an extension here.

This review was read-only. No source, configuration, tests, existing documentation, or evidence were modified. No tests, simulations, formal experiments, or evidence-generation activities were performed.

**Repository integrity before review:** branch `main`; HEAD `6d0b089447ffa917bafb9052db77e20a3703bbb2`; 1,018 staged paths with staged-content SHA-256 `bace1aaff67a500fa387ceb6618e6e7e96142baf8471e8a81e193413882da222`; the sole unstaged tracked change was `.gitignore`, with diff SHA-256 `bcdc140e1707253a8bc1c9a00b6c32048e7d6696b184c7fdfb4e289a473a713c`; 36 pre-existing untracked files. Final verification must confirm this review is the only added file and those fingerprints remain unchanged.
