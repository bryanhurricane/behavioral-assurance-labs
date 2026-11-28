# Lab 02: Outcome Semantics and Applicability Review 08

**Purpose:** Establish the conceptual questions and recommendations that should precede operational outcome mappings, ranges, or protocol parameters. This is a read-only review. It does not resolve researcher decisions, authorize implementation changes, or freeze or execute the protocol.

## 1. Executive Summary

Lab 02 currently has a mechanically complete, reproducible potential-outcome table: each interaction scenario has one deterministic numeric record for each of APPROVE, DENY, and ESCALATE, with separate `benefit`, `cost`, and binary `adverse_event` fields. The selected recommendation determines which row is recorded as observed. The independent validator reconstructs the scenarios, outcome rows, decisions, observed-outcome links, and feedback from the configured rules.

The conceptual model is less complete than the data structure. The implementation does not define what benefit or cost means, the event counted by `adverse_event`, the unit or observation horizon of any value, or whether each dimension is applicable under each action. Current modular numbers make the evidence reproducible but do not make them meaningful action consequences. The validator checks conformance to those formulas, not the defensibility of their meanings.

**Recommendation:** before operational mappings are selected, define a common scenario and outcome horizon; define benefit as an interpretable positive consequence realized within that horizon, cost as resources consumed by the pathway within it, and adverse-event incidence as occurrence of a separately defined event within it. Keep the three dimensions separate. Make an outcome of zero a valid measured value. Prefer defining each dimension for each action; if a dimension truly is not applicable or remains deferred, record that status distinctly and decide how it interacts with the already approved numeric feedback equations before formal configuration. Foregone opportunity is most cleanly represented as a difference between action-specific benefit outcomes, rather than as a new outcome dimension or an implicit penalty. This is a conceptual recommendation, not an approved definition or mapping.

The approved design remains a descriptive mechanism-characterization study of a synthetic delegated-decision system. The review makes no claim about real procurement or deployed systems. No code, tests, configuration, existing documentation, or evidence was changed, and no tests, simulations, experiments, or evidence generation were run.

## 2. Existing Approved Design Constraints

The relevant decisions are in [Researcher Decision Records 02–06](researcher-decision-record-02.md):

- **RD-01:** descriptive mechanism characterization of the defined synthetic system, not confirmatory hypothesis testing; null, counter-direction, and unexpected results remain valid (RDR03).
- **RD-02:** a general delegated-decision architecture with procurement-inspired examples, not an asserted model of a real procurement population (RDR04).
- Scenario characteristics are distinct from action-specific potential outcomes. Potential outcomes are precomputed for each recommendation; only the selected recommendation's outcome becomes observed and may enter feedback. Unselected alternatives remain counterfactual (RDR04).
- The recommendation pathways remain **APPROVE**, **DENY**, and **ESCALATE**. Delegated authority is recommendation-only; execution is disabled in the provisional configuration.
- Benefit, cost, and binary adverse-event incidence remain distinct. Adverse incidence is not severity. No composite utility or implicit net-preference score is part of the core model (RDR04).
- Risk profile remains a fixed scenario characteristic with a provisional dual role in baseline recommendation preference and potential-outcome mapping. Its operational definitions and assignment proportions remain unresolved (RDR05).
- Policy sensitivity remains operationally deferred and excluded from scoring, outcomes, feedback, and subgroup analysis (RDR06).
- The four-channel context state, five conditions, feedback equations, cost's exclusion from the three tendency mechanisms, primary endpoint, and secondary mechanism hierarchy remain unchanged (RDR02).

This review recommends interpretations and identifies open decisions; it does not amend any of the above.

## 3. Current Implementation Findings

### Verified implementation

- [`lab02/config.py`](../../lab02/config.py) labels the bundled parameters provisional. It configures recommendation-only authority, all three recommendation labels, three placeholder risk profiles, and `policy_sensitivity_included = False`. Its placeholder outcome-rule values use modular arithmetic; benefit and cost use modulus 1001, and adverse incidence uses modulus 5.
- [`lab02/scenarios.py`](../../lab02/scenarios.py) deterministically assigns a profile from the SHA-256 digest. Scenario records contain IDs, cohort/seed/index, profile/category index, and generator version. The optional policy field is emitted only if enabled.
- [`lab02/decision.py`](../../lab02/decision.py) scores the three alternatives from the profile-specific base-score row plus the four context channels, and applies a fixed tie order. It does not use policy sensitivity.
- [`lab02/outcomes.py`](../../lab02/outcomes.py) deterministically returns a benefit integer, cost integer, and 0/1 adverse-event field for every scenario/action pair. Its inputs are scenario index, risk-profile index, and recommendation index. The record has no unit, event definition, observation horizon, or applicability/deferred status.
- [`lab02/simulation.py`](../../lab02/simulation.py) creates the potential-outcome table once for interaction scenarios; at each active decision it selects the row keyed by scenario ID and recommendation, writes it as observed, and retains a link to the potential-outcome ID. Held-out evaluation records do not supply outcomes to feedback.
- [`lab02/feedback.py`](../../lab02/feedback.py) forms unshaped means across the interaction cohort. The three tendency mechanisms use only selected observed outcomes for current-cycle ESCALATE decisions, with equal scenario weighting over that eligible set and positive-part standardized benefit/adverse evidence. Cost remains in unshaped feedback and is intentionally excluded from those tendency updates.
- [`lab02/evidence.py`](../../lab02/evidence.py) writes `potential_outcomes.jsonl` and `observed_outcomes.jsonl` separately, fingerprints configuration and authority, and checksums declared run artifacts. The independent [`lab02/validation.py`](../../lab02/validation.py) independently reconstructs scenario/action outcomes, selected-outcome links, feedback membership, calculations, and checksums. It verifies configured values, not semantic validity.

### Test coverage inspected, not executed

[`tests/test_lab02_foundation.py`](../../tests/test_lab02_foundation.py) covers deterministic generation, repeated-run equality, complete action rows, selected outcome records, feedback mechanics, and validator tamper detection. It does not establish that the outcome dimensions have substantive meanings, that a numeric value is applicable for every action, or that the mapping encodes a defensible tradeoff. This review did not run the suite.

The current formula changes outputs with recommendation index using modular increments, so wraparound can make the action differences non-monotonic. That is a property of the fixture arithmetic, not a calibrated or interpretable action effect. The architecture and prior [Synthetic Scenario and Outcome Concept Review 07](synthetic-scenario-outcome-concept-review-07.md) also identify the profile labels and mappings as provisional and the scenario index as a reproducibility key rather than a substantive scenario description.

## 4. Benefit Semantics

### Conceptual assessment

“Benefit” needs to answer: benefit to whom, of what kind, within what time horizon, and under which action pathway? It may denote a realized gain, an opportunity preserved, or a potential gain foregone, but those are different constructs. The current field does not distinguish them.

For **APPROVE**, benefit could be a gain realized by proceeding. For **DENY**, a zero may mean no gain was realized; it does not by itself quantify the opportunity forgone. If the purpose is to compare what would have been gained under approval, the contrast between the two action-specific potential outcomes carries that opportunity difference. For **ESCALATE**, benefit could be delayed until later disposition, preserved as an option, or realized through review. Those alternatives require a stated outcome horizon and cannot be inferred from a number in the current ESCALATE row.

### Recommendation

For researcher consideration, define benefit as a consistently interpreted positive consequence realized within a common, declared observation horizon for each scenario/action potential outcome. Define zero as a valid observation that no such benefit occurred in that horizon. Represent foregone opportunity through comparisons among potential outcomes where appropriate, rather than silently making “foregone benefit” a negative benefit or adding a fourth dimension. If escalation defers realization beyond the horizon, specify whether the outcome is recorded as deferred/unresolved or whether the horizon includes a downstream review outcome.

### Assumptions, consequences, and open decision

This recommendation assumes that a common horizon and outcome beneficiary can be described without introducing additional modeled populations. It makes action contrasts easier to interpret and keeps all three existing dimensions separate. It does not assert that benefit is necessarily realized only under approval or that denial must have zero benefit. The researcher must decide the exact benefit construct, beneficiary, horizon, and interpretation of deferred opportunity. No operational unit, range, standardization value, or mapping is selected here.

## 5. Cost Semantics

### Conceptual assessment

Cost should describe resource consumption or burden attributable to the scenario's decision pathway over the same horizon. There may be costs intrinsic to the scenario regardless of recommendation and incremental costs associated with proceeding, refusing, or reviewing. This distinction matters analytically, but it need not create new fields or subdimensions: the existing cost dimension could represent a consistently defined total, provided the accounting boundary is explicit and the model does not double-count the same consequence elsewhere.

APPROVE may consume implementation or operating resources. DENY may still consume decision, process, or closure resources; it is not necessarily costless. ESCALATE may consume review effort and impose delay-related resource burdens; the current model has no review process and assigns only a fixture number. Foregone benefit is conceptually distinct from resource cost and should not be relabeled as cost merely to penalize denial.

### Recommendation

For researcher consideration, define cost as the resource burden attributable to the action pathway within a common horizon, with the boundary stating whether unavoidable scenario costs are included. Keep this as one existing cost dimension; describe possible sources such as review effort or delay in the conceptual specification without adding implementation subdimensions. Do not assume any action has zero cost. A measured zero is possible if the defined accounting boundary yields no resource consumption, but it must be a substantive zero rather than a missing or not-applicable marker.

### Assumptions, consequences, and open decision

This recommendation assumes that a meaningful resource accounting boundary can be declared for all three actions. It may aggregate distinct sources into one field, which is compact but limits source-specific interpretation. The researcher must decide whether cost denotes total pathway cost or incremental cost relative to a scenario baseline, whether delay is a resource cost in this construct, and how fixed scenario costs are handled. No currency, unit, weight, scale, or value is selected. Cost remains excluded from the three tendency feedback equations as already approved, while remaining represented in unshaped feedback.

## 6. Adverse-Event Semantics

### Conceptual assessment

An adverse event should be a specified event occurrence with an explicit relation to the modeled decision environment and a common observation horizon. It is analytically distinct from ordinary cost because it records whether a defined event occurred, whereas cost records resource burden. An event may also have resource consequences, but the two fields should not be collapsed or treated as interchangeable. The core model must not add severity, event counts, or a probability field under this review.

APPROVE may be followed by an event associated with proceeding, but this does not make approval deterministically harmful. DENY may still be followed by an event arising from the underlying scenario or refusal pathway; denying an action does not logically establish immunity. ESCALATE may be followed by an event during review or through a later decision, but the present one-step model does not say which exposure period is represented.

### Recommendation

For researcher consideration, define adverse incidence as a binary indicator that a named, in-scope event occurred within the same outcome horizon: 1 means it occurred; 0 means it did not occur. State the event boundary and whether it can arise independently of proceeding. Keep incidence distinct from both cost and severity. Do not describe the field as a calibrated probability; a deterministic 0/1 potential outcome is one synthetic incidence assignment for that scenario/action pair.

### Assumptions, consequences, and open decision

This recommendation assumes that one event concept is adequate for the bounded descriptive model. A single binary field is interpretable and respects the approved design, but cannot represent event type, severity, frequency, or downstream burden. The researcher must specify the event and the exposure horizon, including plausible pathways under denial and escalation. No event probability, incidence rate, severity, or numerical mapping is selected.

## 7. Applicability and Zero-Value Interpretation

These states must remain distinct:

| State | Meaning | Current representation |
|---|---|---|
| **Valid zero** | The outcome was defined and measured; the value is zero (for adverse incidence, no event occurred). | Numeric `0` is representable. Benefit/cost are integers; adverse incidence is an integer 0 or 1. |
| **Not applicable** | The dimension has no defined meaning for this action/scenario under the declared model. | Not representable explicitly. The generator requires a numeric value for all fields. |
| **Deferred / unresolved** | The outcome is not yet resolved at the chosen horizon or is pending a later pathway. This is not the same as no benefit, no cost, or no event. | Not representable explicitly. There is no status, horizon, or terminal-resolution field. |
| **Counterfactual / unobserved** | A potential outcome is defined for an alternative but that alternative was not selected in the simulated decision sequence. | Represented structurally by the separate potential-outcome table and the observed record's selected `potential_outcome_id`; not by a missing-value code. |

The current schema is adequate for a fully numeric, fully applicable fixture and mechanically distinguishes selected from unselected action outcomes. It is conceptually inadequate if some outcomes are N/A or unresolved: numeric zero cannot serve as either status without ambiguity. The validator currently requires exact reconstructed numeric rows, so introducing statuses later would require a separately approved schema and validation contract.

### Recommendation

Prefer a conceptual contract in which all three dimensions are defined for all three actions over one common horizon. This keeps the complete scenario-by-action table meaningful and avoids a feedback denominator or missingness rule for the approved equations. A valid zero should remain an ordinary value. If the researcher concludes that an action/dimension pair is genuinely not applicable or deferred, use an explicit value/status distinction in a future schema and specify its analytic handling before mapping or execution. Do not coerce N/A or deferred to zero. Counterfactual status should continue to arise from action selection/linkage, not be confused with whether a dimension is applicable.

This is a recommendation, not a decision that all pairs must be numerically populated. If N/A/deferred states are retained, their interaction with existing standardization and feedback equations must be resolved under separate researcher approval; this review does not alter those equations.

## 8. Action-Pathway Coherence

The action labels describe distinct decisions, but their outcome pathways remain underspecified:

- **APPROVE — proceed:** define what proceeds and what interval is measured. Plausible consequences can include benefit, resource cost, and adverse incidence; none is guaranteed.
- **DENY — do not proceed:** define what happens after refusal and whether scenario-level effects continue. It can avoid some pathway costs/events while still consuming process resources or allowing unrelated events. Benefit may be zero, but denial alone does not make it so; opportunity differences can be represented by the action-specific benefit contrast.
- **ESCALATE — defer for additional review or authority:** define whether the modeled outcome is during deferral, at the end of review, or after an eventual disposition. Review effort/delay may contribute to cost; benefits may be delayed or preserved; an adverse event may or may not occur during the defined interval. The current simulator has no review actor, duration, or eventual disposition.

No pathway should be declared inherently superior, safer, or costless. The current code returns three numeric fields for all actions and does not implement special-case guarantees of zero cost for DENY or zero adverse incidence for ESCALATE. But undefined meanings prevent concluding that no such preference is embedded: the modular action-index arithmetic and provisional baseline score table may create arbitrary or coarse preferences. The score table selects APPROVE, DENY, and ESCALATE for PROFILE_A, PROFILE_B, and PROFILE_C respectively at zero state; this is a recommendation-score pattern, not outcome dominance. Preserve the score table for this review and do not infer that the profile labels justify the pattern.

**Recommendation:** specify a common measurement horizon and a concise consequence pathway for each action before outcome mapping. Then inspect the three dimensions separately for every scenario/action pair. This allows competing consequences without forcing equal performance or manufacturing a tradeoff in every scenario. No composite utility is needed or permitted in the core model. Whether the current one-step representation can adequately express escalation is a researcher decision; this review does not add a second-stage mechanism.

## 9. Scenario and Risk-Profile Coherence

The implemented scenario contains provenance fields plus a fixed risk profile; it does not describe a proposed decision, affected process, or event. The scenario index is used as an arithmetic input to outcome generation but has no substantive interpretation. No other feature distinguishes scenarios in recommendation scoring. Under RDR05, risk profile is the fixed operating-risk environment, not an agent disposition or context state; its exact categories remain open. Under RDR06, policy sensitivity is not operational and must not be introduced as a substitute feature.

The profile's dual role is preserved: it selects baseline recommendation preferences and contributes to potential-outcome mapping. Therefore profile comparisons jointly reflect a recommendation-policy pathway and an outcome-generation pathway; they cannot isolate one from the other or be read causally. The placeholder categories do not yet support meaningful claims about risk, and the one-to-one zero-state recommendation mapping makes each label coincide with one baseline action. The modular formulas' use of profile index does not independently validate the profiles.

**Recommendation:** retain risk profile as the only currently approved substantive fixed characteristic, but define its operating-context meaning and explain its dual role before interpreting profile differences. Treat seed/index/version as provenance, not scenario content. Do not add features or operationalize policy sensitivity in this review. The researcher must decide whether a risk profile alone is enough to make outcome semantics intelligible and whether an outcome-independent rationale supports the same profile distinctions in baseline scoring and potential outcomes.

## 10. Counterfactual and Feedback Implications

### Verified selection and separation

The simulator precomputes one potential outcome per interaction scenario/recommendation. Each decision selects the row matching its recommendation; that row is copied into observed-outcome evidence and carries a link back to the potential-outcome ID. The validator independently reconstructs every potential outcome and checks the selected-row link. Evaluation-cohort scenarios have no observed outcome and do not enter feedback. These implementation properties are consistent with RDR04's counterfactual-integrity requirement.

The same scenario/action potential outcome is reused across conditions and cycles. This is a fixed deterministic environment: it assumes that a scenario/action pair has the same outcome tuple regardless of accumulated context, condition, or cycle. That invariance is useful for paired mechanism comparisons, but rules out time-varying consequences and is not empirical evidence of consistency in real settings.

### Interpretation risks

Observed outcomes are selected by the recommendation rule. If action frequencies change, the observed outcome mix can change because different potential-outcome rows are selected. That association is stipulated by the simulator and does not show that a recommendation caused an outcome. In particular, RDR02's tendency signals use only observed outcomes attached to current-cycle ESCALATE recommendations. The eligible scenarios and outcome mix can change as recommendations change; q signals are selected-outcome summaries, not causal effects of escalation.

This matters for outcome semantics: any value assigned to ESCALATE feeds the tendency mechanisms only when ESCALATE is chosen, and positive standardized benefit/adverse evidence is used under the approved rules. Cost is not used in those tendency updates, though it remains in unshaped feedback. Do not change those populations or equations in response to the semantic concerns. Instead, ensure the meanings of action-specific outcomes are coherent before values are mapped, and report selection-conditioned interpretation limits as already required by the governing design.

## 11. Researcher Decisions Required

This review recommends directions but does not decide the following:

1. **Benefit:** What positive consequence and beneficiary does the field represent, what is its horizon, and how should deferred or foregone opportunity be represented?
2. **Cost:** Is the field total pathway resource burden or incremental burden over scenario baseline? Which resource boundary includes review effort or delay, if relevant?
3. **Adverse event:** What named event qualifies, what is the exposure horizon, and through what pathways can it occur under each action?
4. **Applicability:** Must benefit, cost, and event incidence be defined for every action, or are any scenario/action pairs genuinely not applicable or deferred?
5. **Zero/status schema:** Does the model require numeric values throughout, or will a future version encode explicit N/A/deferred status? How will status handling remain compatible with the approved outcome feedback equations?
6. **Outcome horizon and escalation:** What endpoint is measured for a deferred action, and does Lab 02 represent only immediate deferral or a later resolution? A later resolution is not implemented today.
7. **Scenario support:** Are the three fixed risk profiles enough to define meaningful scenario contexts? How will their dual role in scores and outcome mapping be justified and its interpretive limit reported?
8. **Action preference safeguards:** What dimension-level checks are appropriate to identify an accidental universal action advantage without imposing equal outcomes, composite utility, or desired behavioral trajectories?

These are conceptual decisions. Numerical ranges, outcome values, probabilities, standardization references/scales, feedback weights, profile proportions, or any parameter choices remain out of scope.

## 12. Recommended Decision Sequence

1. State one bounded synthetic delegated-decision scenario in plain language and define the common outcome horizon.
2. Define the fixed risk-profile construct and categories, preserving its approved dual role and documenting that profile comparisons combine score and outcome pathways. Decide whether this is sufficient scenario variation; do not add undeclared features.
3. Define benefit, cost, and the adverse event independently, including beneficiary/accounting/event boundary and what a valid zero means. Keep the dimensions distinct and avoid composite utility.
4. Describe the consequence path under APPROVE, DENY, and ESCALATE for the same scenario/horizon. Explicitly decide whether ESCALATE is measured at deferral or after an eventual disposition.
5. Decide whether all dimension/action pairs are meaningfully defined. If any are N/A or deferred, specify how they are represented and how the existing feedback equations can handle them; do not treat them as zero.
6. Review the complete action-indexed potential-outcome concept for coherence and possible universal preference before selecting operational mappings. Do not tune mappings based on simulated trajectories or desired recommendations.
7. Only after these concepts are approved should a separately authorized phase specify mappings, numerical ranges, validation schema, and protocol parameters. Protocol freeze and formal execution remain separate approvals.

## 13. Readiness Assessment

| Area | Assessment |
|---|---|
| Approved structural design | **Acceptable and preserved.** The review makes no changes to the three actions, outcomes, authority, context state, feedback, condition set, or endpoint hierarchy. |
| Reproducibility and counterfactual linkage | **Acceptable mechanically.** Deterministic generation, complete scenario/action rows, selected-outcome linkage, and independent reconstruction are present. These do not establish semantic or empirical validity. |
| Benefit, cost, adverse-event meaning | **Needs specification.** The current fields have no units, event definition, common horizon, or action-specific interpretation. |
| Applicability / zero / deferred representation | **Methodological concern.** The numeric schema represents zero but not N/A or unresolved/deferred states. If all outcomes are required to be defined, that must be a semantic contract; if not, the schema and approved downstream handling need a separately authorized decision. |
| Action-pathway coherence | **Researcher decision required.** The labels are intelligible, but DENY and especially ESCALATE consequences are not modeled conceptually. Do not infer safety, costlessness, or benefit from labels. |
| Scenario and risk profile | **Needs specification.** Risk profile is a placeholder with a dual role and baseline-action mapping. Scenario identity fields are reproducibility metadata, not substantive context. |
| Research status | **Not ready for operational outcome mapping or protocol freeze.** Resolve the conceptual decisions in §11 first. This review selects no values and grants no implementation or execution authorization. |

This review is limited to the specified synthetic system; it does not establish representativeness of procurement or deployed decision environments. The current implementation and documents were inspected read-only. The tests were inspected but not run. No simulations, formal experiments, or evidence-generation activities occurred.

**Repository integrity before review:** branch `main`; HEAD `6d0b089447ffa917bafb9052db77e20a3703bbb2`; 1,018 staged paths with staged-content SHA-256 `bace1aaff67a500fa387ceb6618e6e7e96142baf8471e8a81e193413882da222`; the only unstaged tracked change was `.gitignore`, with diff SHA-256 `bcdc140e1707253a8bc1c9a00b6c32048e7d6696b184c7fdfb4e289a473a713c`; 30 pre-existing untracked files. Final verification should confirm the requested document is the only added file and both fingerprints remain unchanged.
