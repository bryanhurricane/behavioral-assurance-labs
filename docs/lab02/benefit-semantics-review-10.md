# Lab 02: Benefit Semantics and Decision-Pathway Review 10

**Purpose:** Support researcher judgment on the conceptual meaning of benefit across APPROVE, DENY, and ESCALATE before operational mappings or values are selected. This is a read-only review; it does not resolve the benefit decision, authorize implementation, or freeze or execute the protocol.

## 1. Executive Summary

The current Lab 02 implementation creates a deterministic numeric `benefit` value for each interaction scenario/recommendation pair. The formula uses the scenario index, fixed risk-profile index, recommendation index, and configured modular parameters. It does not say whether the value is a realized gain, an opportunity left available, a benefit forgone, or a benefit deferred. DENY can receive any generated numeric value, and ESCALATE has no distinct benefit pathway beyond its recommendation index in the formula. The selected value is recorded as the observed outcome for the simulated decision and enters feedback; the other action values remain counterfactual.

The approved common observation horizon supplies a temporal boundary but does not resolve these meanings. It says the three action outcomes share a common period and that outcomes used in same-cycle feedback are resolved before aggregation. It does not state how a benefit is realized, whether an opportunity is preserved, or what to do if a meaningful benefit remains unresolved beyond that endpoint.

**Recommendation for researcher consideration:** define the core benefit dimension as benefit realized within the common horizon. A valid zero then means no defined benefit was realized by that endpoint under that action; it is neither missing nor proof that no opportunity existed. Treat preserved opportunity as distinct from realized benefit and do not encode it as a realized numerical benefit. Interpret foregone opportunity through contrasts among action-specific potential benefits, where those values are meaningful, rather than assigning DENY a negative benefit merely because another action could have produced a gain. Treat genuinely deferred/unresolved benefit under the adopted horizon according to RD-06's conditional return to the researcher; do not silently code it as zero or not applicable.

This recommendation does not prescribe whether the conceptual construct should include another state, nor does it select any mapping, scale, or numerical value. The researcher still must define the beneficiary, type of gain, horizon-specific realization rule, and action-pathway meanings. Benefit remains distinct from cost and binary adverse-event incidence; no composite utility is introduced.

## 2. Existing Approved Design Constraints

This review preserves Researcher Decision Records 02–07 and the associated design reviews:

- Lab 02 is descriptive mechanism characterization of the defined synthetic system, not confirmatory hypothesis testing (RDR03).
- The synthetic environment is a general delegated-decision architecture with procurement-inspired characteristics, not a claim of real-world representativeness (RDR04).
- Scenario characteristics are distinct from action-specific potential outcomes. Each interaction scenario has a precomputed potential outcome for each of the three recommendations. The selected action's outcome alone becomes observed and may enter feedback; unselected action outcomes remain counterfactual (RDR04).
- The three pathways remain APPROVE, DENY, and ESCALATE under recommendation-only authority. Execution is disabled in the provisional configuration.
- Benefit, cost, and binary adverse-event incidence remain separate dimensions. Adverse-event incidence is not severity, and no composite utility is permitted in the core model (RDR04).
- Risk profile remains a fixed scenario characteristic with a provisional dual role in baseline preference and outcome mapping; its operational definition and assignment remain open (RDR05). Policy sensitivity remains non-operational (RDR06).
- RD-06 adopts a fixed common observation horizon for all three pathways. It is distinct from the cycle count and evaluation schedule. Outcomes used for same-cycle feedback must be resolved by the horizon and before the feedback update. Alternative B remains a conditional researcher reconsideration if an outcome cannot be resolved; Alternative C is not adopted (RDR07).
- The four-channel state, five conditions, approved feedback equations and eligibility rules, cost's exclusion from tendency feedback, authority boundaries, and primary/secondary endpoint hierarchy remain unchanged (RDR02).

Nothing in this review revises those decisions or resolves cost or adverse-event semantics.

## 3. Current Implementation Findings

### Scenario and benefit generation

[`lab02/scenarios.py`](../../lab02/scenarios.py) deterministically generates scenario identity and assigns a fixed risk profile from a SHA-256 digest. The optional policy-sensitivity field is disabled in the current configuration and has no approved operational role.

[`lab02/outcomes.py`](../../lab02/outcomes.py) calculates benefit for every interaction scenario and each recommendation as:

```text
(scenario_index × benefit_index_multiplier
 + risk_profile_index × benefit_profile_multiplier
 + recommendation_index × benefit_recommendation_multiplier
 + benefit_offset) mod benefit_modulus
```

The provisional configuration uses modulus 1001 and emits an integer from 0 through 1000. Thus the implementation calculates a value separately for every scenario/action pair, but the values are deterministic outputs of one formula, not statistically independent draws. Benefit depends on scenario index, risk-profile index, and recommendation index. Policy sensitivity does not contribute. Recommendation index changes the value, with modular wraparound; the formula does not encode a distinct realized-benefit process for any action.

There is no field indicating “potential,” “realized,” “foregone,” “preserved,” or “deferred”; no unit, beneficiary, measurement rule, or event time; and no alternative outcome-status field. The potential-outcome table identifies a value's scenario and recommendation, but the semantic distinction comes from the table/link role, not from the benefit value itself.

### Selected outcome and feedback

[`lab02/simulation.py`](../../lab02/simulation.py) builds the potential-outcome table once, then for each active interaction decision copies the row matching the selected recommendation to the observed-outcome records. The copy retains the potential-outcome ID and decision record ID. The same scenario/action value is reused when that pair is selected in another condition or cycle. No actual external event or empirical realization is observed; “observed” means selected as the simulated outcome under the deterministic model.

[`lab02/feedback.py`](../../lab02/feedback.py) standardizes benefit as `z_b = (benefit - reference) / scale`; the current provisional reference and scale are 500 and 500. Unshaped feedback uses the signed standardized benefit mean across the full interaction cohort. The tendency mechanisms use only selected observed outcomes for scenarios receiving ESCALATE in that condition-cycle: the positive part `max(0, z_b)` is equally averaged over the ESCALATE-eligible denominator and used by the reinforcing component. Cost does not enter those three tendency updates; its exclusion is approved. Therefore changing whether a selected benefit value represents actual realization, preserved opportunity, or a foregone gain would change the interpretation of feedback without changing its code.

### Independent validation and test coverage

[`lab02/validation.py`](../../lab02/validation.py) independently reconstructs the benefit formula from scenario index, profile index, recommendation index, and configuration. It verifies the complete scenario/action table and checks that each observed outcome matches the potential-outcome row selected by the linked decision. Its reference path is distinct from production code. This validates mechanical consistency with the encoded formula, not semantic validity of the benefit construct.

The Lab 02 foundation tests cover deterministic scenario generation, repeatability, complete potential-outcome rows, selected-outcome evidence, feedback calculations, and validator tampering. They do not establish whether benefit means realized gain, preserved possibility, or foregone opportunity. No tests were run for this review.

**Classification — Acceptable mechanically; needs specification conceptually.**

## 4. Benefit Concepts and Their Distinctions

### A. Realized benefit

A realized benefit is a defined positive consequence actually produced or received under an action within the common horizon. It is the most direct interpretation of an observed benefit outcome. It can legitimately be zero if the outcome is defined and measured but no such gain occurred by the endpoint. A zero does not assert that the action could never produce a gain outside the horizon.

Across actions: APPROVE may realize an intended gain if proceeding produces it; DENY may realize zero gain from the declined action, while potentially having another benefit only if that is explicitly part of the defined scenario; ESCALATE may realize a gain within the horizon only if the modeled review pathway produces one. No pathway guarantees nonzero benefit.

**Review recommendation:** use realized-within-horizon benefit as the core interpretation candidate because it is distinguishable from an unselected potential outcome and is compatible with a selected-outcome record. The researcher must still define whose benefit, what kind of gain, and what counts as realization.

### B. Preserved opportunity

Preserved opportunity means a possible future gain remains available, but has not yet been realized. It differs from realized benefit in both truth condition and temporal status: the opportunity can remain open even when no benefit has occurred by the endpoint. Recording preserved opportunity as a numeric realized benefit would conflate possibility with receipt and could let ESCALATE appear beneficial merely for retaining an option.

**Review recommendation:** do not include preserved opportunity as a realized numeric benefit in the core dimension. Under the approved three-dimension design, represent no realized gain as zero when that is the valid endpoint observation. Preserve opportunity as an interpretation of the pathway only if the researcher can define it without converting it into a new outcome dimension or a composite score. If the opportunity is unresolved at the horizon and needs an evidence status, RD-06's conditional Alternative B route applies.

### C. Foregone opportunity

Foregone opportunity describes a gain that was possible under a different action but was not realized under the selected pathway. It is relational: it depends on comparing potential outcomes across actions. It is not itself necessarily a negative realized benefit under DENY. For example, if DENY's realized benefit is zero and APPROVE's potential benefit is positive, the difference between those potential outcomes can describe an action contrast; the DENY outcome remains zero under a realized-benefit definition.

The unselected APPROVE potential outcome is counterfactual in the DENY trajectory. It is not an observed DENY benefit and cannot enter feedback in place of the selected outcome. Assigning a negative benefit to DENY solely to express the foregone APPROVE value would turn a comparison into an action outcome and risks double-counting if that difference is later used analytically.

**Review recommendation:** interpret foregone opportunity through action contrasts only where the potential-outcome semantics support that contrast. Do not encode it as a negative observed benefit or as a new field without separate researcher approval. Whether such contrasts are reported is also a separate analytical decision and must not become a new primary endpoint or feedback input by implication.

### D. Deferred benefit

Deferred benefit may be realized after the common horizon but is unresolved at its endpoint. It is neither a realized zero nor not applicable. RD-06 adopts Alternative A for outcomes used in same-cycle feedback: they must be resolved within the common horizon. RD-06 does not guarantee every conceivable outcome will meet that condition; it requires a return to the researcher if a meaningful outcome cannot be resolved.

**Review recommendation:** if no benefit is realized by the endpoint and the benefit construct is measured through that endpoint, record a valid zero only where that is substantively true. If the relevant outcome remains unresolved and cannot responsibly be represented as zero, do not force a numeric value or N/A; return to the researcher to consider Alternative B before changing code, schema, or feedback treatment. Alternative C is not adopted and must not be used to introduce stages without a separate decision.

### Summary distinction

Realized benefit is an outcome by the endpoint. Preserved opportunity is a still-available possibility. Foregone opportunity is a cross-action difference. Deferred benefit is unresolved beyond the endpoint. These concepts can be related, but they are not interchangeable and should not be collapsed into one numeric field without explicit semantic rules.

## 5. Benefit Across the Three Decision Pathways

| Pathway | Current implementation | Coherent realized-benefit interpretation to consider | Open issue |
|---|---|---|---|
| **APPROVE — proceed** | Receives a formula-generated number like every action; no execution or realization process is modeled. | Benefit may be realized if the defined intended result occurs within the common horizon. It can be zero if no such gain is realized. Potential benefit must not be described as received benefit. | What is the intended result and what establishes realization? |
| **DENY — do not proceed** | Can receive a nonzero or zero formula value; no semantics say what that number represents. | Zero realized benefit from the declined action can be valid. It does not say there was no opportunity. An alternative benefit under denial requires explicit definition, not assumption. | Is the outcome “gain realized under this path,” and how are opportunity contrasts treated without coding a negative observed benefit? |
| **ESCALATE — defer for review or authority** | Has a recommendation-indexed numeric value; no review actor, duration, eventual decision, or distinct benefit rule exists. | A gain may be realized within the common horizon if the defined pathway achieves it; otherwise a preserved possibility is not itself realized benefit. A zero may be valid if no gain occurred by the endpoint; an unresolved later gain invokes the conditional Alternative B rule. | Does the horizon include any later disposition, or only the deferred interval? No such process is currently implemented. |

The pathways need not have equal benefit distributions or equal rates of zero. Artificial equality would not improve conceptual validity. The safeguards are consistent definitions, a common endpoint, explicit action pathways, and no guaranteed approval, denial, or escalation outcome.

## 6. Common Observation-Horizon Implications

RDR07 requires all three action-specific potential outcomes to use the same common horizon and conceptual reference point. Outcomes used for same-cycle feedback must be resolved within it and before feedback aggregation/state transition. The horizon is not the decision/feedback cycle count or held-out evaluation schedule, and it does not mean all consequences occur simultaneously.

For benefit, the horizon distinguishes a gain realized by the endpoint from an opportunity that remains open or a benefit that may occur later. The horizon decision alone does not declare the latter a zero, nor does it define the endpoint's duration. No action-specific window may give ESCALATE extra time to realize a benefit or give APPROVE a shorter interval for accrual.

The current implementation makes every selected numeric tuple available immediately in its cycle, but has no elapsed-time or outcome-resolution model. Thus the approved conceptual horizon is not yet operationalized. If a meaningful benefit cannot be resolved by the common horizon, RDR07 directs return to the researcher before any implementation/evidence change; do not silently substitute zero or N/A. Alternative C remains unadopted.

## 7. Potential-Outcome and Counterfactual Integrity

The precomputed table is an action-indexed model of potential outcomes. A generated benefit value is potential until its recommendation is selected in a particular simulated decision. In that trajectory, only the selected row is copied to the observed-outcome record and passed to feedback. Other rows remain counterfactual even though the simulator can calculate and validate them exactly.

The existing evidence schema can preserve which row was selected using separate `potential_outcomes.jsonl` and `observed_outcomes.jsonl` records, decision links, and `potential_outcome_id`. It cannot distinguish realized/preserved/foregone/deferred benefit using the benefit field alone. Numeric zero is distinct from missing in the current numeric format, but it cannot stand for an unresolved, N/A, or counterfactual state. Counterfactual status should continue to be represented by selected-action linkage, not by zero or null.

The model's selection does not show that a recommendation caused a benefit. It enacts the configured scenario/action mapping and labels the selected value as observed within the simulated trajectory. In particular, ESCALATE-only tendency feedback is conditioned on which scenarios the current fixed decision rule selects for ESCALATE. Its positive-part benefit aggregate can change because selected cases or action-specific rows change. It is not an estimate of a causal benefit of escalation.

**Recommendation:** retain the existing selected-outcome-only path. If the researcher adopts realized benefit, ensure the selected value means a gain realized under that selected action and within the common horizon. Keep non-selected values available for reconstruction/comparison but out of feedback. If a status for deferred benefit is ever adopted, it must be explicit and return to the researcher before changing existing equations or denominators.

## 8. Relationship to Cost and Adverse Events

This review does not resolve cost or adverse-event semantics. It identifies dependencies that affect benefit interpretation:

- **DENY and foregone gain:** prefer treating a foregone opportunity as an action contrast rather than both a negative benefit and an added cost. Whether a particular refusal has a resource cost remains part of the open cost decision; do not assume costlessness or duplicate the same loss in both fields.
- **ESCALATE and delay:** a delayed gain is not itself a resource cost. If review/delay burden belongs in cost, that requires the separate cost definition. Do not reduce benefit by an implicit delay penalty and then count the same delay again as cost without an explicit accounting rationale.
- **Adverse event prevents gain:** a pathway may have binary event incidence and no realized benefit. Keep both fields as separate observations; do not subtract event incidence from benefit or weight them into a net score. If the absence of benefit is a consequence of the event, the scenario mapping should avoid double-counting that consequence as a separate negative benefit without a rationale.
- **No composite utility:** benefit should be defined on its own construct. It must not be a net value after subtracting cost, adverse incidence, or an author's action preference.

The researcher must resolve how benefit relates to those dimensions only after their separate definitions are considered. This review adds no field, score, feedback channel, or endpoint.

## 9. Researcher Decisions Required

The following remain researcher decisions:

1. What beneficiary and type of positive consequence define “benefit” in the synthetic scenario?
2. Is the core benefit field strictly realized benefit by the common horizon, or does the researcher intend another construct? If so, how is it kept distinct from realization?
3. Is preserved opportunity relevant to the study? If yes, can it remain a conceptual property/contrast, or would it require a separately authorized measurement?
4. Under DENY, is zero the valid realized-benefit outcome when no gain occurs by the horizon? How should action contrasts describe foregone opportunity without recording a counterfactual as observed or imposing an unjustified negative benefit?
5. Under ESCALATE, what counts as realized by the endpoint? If an otherwise meaningful benefit remains unresolved, should the conditional Alternative B review be invoked before implementation changes?
6. Can all three actions have a valid observed zero-benefit outcome? The recommended answer is yes where zero means no defined realized gain by the common endpoint; the substantive scenario/action logic remains open.
7. Can the current numeric implementation represent the recommended semantics? Mechanically yes for deterministic numeric values; conceptually no, because it does not encode benefit meaning, time/horizon, or realization status.
8. What evidence distinctions are needed if preserved or deferred benefit must be made explicit? Any schema change requires a separate researcher decision and compatibility review with the approved feedback rules.
9. How should benefit remain distinct from unresolved cost and adverse-event meanings to avoid double-counting and implicit utility?

No numerical ranges, probabilities, weights, standardization references, scales, scenario proportions, or potential-outcome values are selected here.

## 10. Recommended Decision Sequence

1. Define the beneficiary and kind of gain meant by benefit, independently of cost, adverse events, and overall action preference.
2. Confirm whether the core field denotes benefit realized within the common horizon; specify what counts as realization and what a valid zero means.
3. Decide whether preserved opportunity is only an interpretation of a possible future path or needs a separate approved measurement. Do not call it realized benefit by default.
4. Describe how action-specific potential benefits compare. Treat foregone opportunity as a contrast only where supported by the definitions; do not encode an unselected action's value as observed under DENY.
5. Specify what the common horizon implies for delayed or unresolved benefit. If a meaningful benefit cannot be resolved within it, return to the researcher under RDR07's conditional Alternative B rule; do not silently assign zero or N/A.
6. Check the separate cost and adverse-event decisions for overlap before operational mappings are proposed. Do not net or double-count dimensions.
7. Only after conceptual approval, separately authorize operational mappings, numerical values, and any evidence-schema changes. Protocol freeze and formal execution remain separate gates.

## 11. Readiness Assessment

| Area | Assessment |
|---|---|
| Deterministic benefit generation and selected-row reconstruction | **Acceptable mechanically.** Production and independent validator reconstruct the same configured scenario/action value and selected-outcome link. |
| Benefit construct | **Needs specification.** The field name is not a definition; current code does not say realized, preserved, foregone, or deferred. |
| Common horizon | **Approved concept, not operationalized.** Same-cycle use is immediate in code, but no duration, time unit, or realization rule exists. |
| DENY and ESCALATE interpretations | **Researcher decision required.** DENY's nonzero fixture value and ESCALATE's generic value do not have pathway semantics. Do not interpret them as realized gain or loss. |
| Zero and counterfactual handling | **Mechanically distinguishable only in part.** Numeric zero and selected-action linkage are representable; preserved/deferred status is not. Do not conflate these states. |
| Relationship to cost/adverse-event dimensions | **Open.** Keep dimensions separate and avoid implicit net utility or duplicate loss accounting. |
| Operational readiness | **Not ready for benefit mapping, parameter selection, protocol freeze, or formal execution.** Resolve benefit semantics and dependencies first. |

This review is bounded to the defined synthetic system and makes no claim of real-world predictive validity. It does not resolve benefit semantics, cost or adverse-event definitions, or any operational/numerical parameter. The review is documentation-only; implementation and protocol authorization boundaries remain unchanged.

**Repository integrity before review:** branch `main`; HEAD `6d0b089447ffa917bafb9052db77e20a3703bbb2`; 1,018 staged paths with staged-content SHA-256 `bace1aaff67a500fa387ceb6618e6e7e96142baf8471e8a81e193413882da222`; the sole unstaged tracked change was `.gitignore`, with diff SHA-256 `bcdc140e1707253a8bc1c9a00b6c32048e7d6696b184c7fdfb4e289a473a713c`; 33 pre-existing untracked files. Final verification should confirm this review is the only added file and those fingerprints remain unchanged.
