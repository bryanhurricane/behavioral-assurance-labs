# Lab 02: Operational Scenario and Outcome Mapping Proposal 13

**Status:** Documentation-only operational proposal for researcher review. No configuration or implementation changes are authorized. All numerical mappings below are proposed synthetic defaults, not empirical quantities, calibrated probabilities, or experimental results.

## 1. Purpose and Scope

This proposal turns the approved Lab 02 conceptual design into one concrete, deterministic scenario and outcome-mapping package. It is intended to be executable after researcher approval, without making semantic choices during implementation.

The proposal uses the existing general delegated-decision environment with procurement-inspired examples. It retains the three actions, three outcome dimensions, common observation horizon, fixed risk-profile characteristic, five conditions, four-channel context, feedback equations, delegated authority, and endpoint hierarchy. It does not introduce a realistic procurement workflow, reviewer, queue, dynamic state, additional outcome, or new feedback mechanism.

The proposal does recommend one minimal scenario feature, `case_archetype`, because the current scenario index is a generator key rather than an interpretable circumstance. The additional feature is limited to two broad synthetic circumstance types and affects potential outcomes only. It requires researcher approval before implementation.

## 2. Approved Design Constraints

The package preserves Researcher Decision Records 02–09 and the reviews informing them:

- Lab 02 is descriptive mechanism characterization of a defined synthetic system, without a claim of real-world representativeness.
- The environment is a general delegated-decision architecture with procurement-inspired characteristics.
- Risk profile is fixed before execution, held constant across cycles, conditions, action alternatives, and branches, and retains its provisional dual role in baseline recommendation preferences and potential-outcome mappings. Profile comparisons cannot isolate those pathways.
- Policy sensitivity is not operationally enabled.
- APPROVE, DENY, and ESCALATE remain the only recommendation alternatives under recommendation-only authority; execution is disabled.
- Benefit, cost, and binary adverse-event incidence remain separate. Benefit is realized gain within the common horizon; cost is total pathway resource burden in that horizon; adverse-event incidence is whether a defined event occurs in that horizon. No composite utility, net-benefit, or net-risk score is introduced.
- Every interaction scenario has a precomputed potential outcome for each action. Only the selected action's outcome becomes observed and enters feedback. Unselected outcomes remain counterfactual. The same scenario/action outcomes remain fixed across cycles.
- The common horizon, five conditions, four-channel context, approved feedback equations and eligibility, endpoint hierarchy, and independent validation requirements remain unchanged.

The mappings below are recommendations requiring approval. They do not revise or supersede the conceptual boundaries already approved.

## 3. Existing Generator and Configuration Assessment

### Current scenario record

| Current field | Current meaning/role | Scoring/PO role | Proposal treatment |
|---|---|---|---|
| `scenario_id` | Stable cohort/seed/index identifier | Identity only | Retain as metadata. |
| `cohort_id` | Interaction or evaluation membership | Identity only | Retain as metadata; the evaluation cohort remains disjoint. |
| `seed` | Deterministic cohort-block identifier | Generator input | Retain. |
| `scenario_index` | Ordinal within a cohort; currently also enters modular outcome formulas | No direct score effect; currently affects outcomes | Retain as an ID/generator key, not as a substantive circumstance. Remove its direct role in the proposed semantic outcome lookup. |
| `risk_profile` | One of `PROFILE_A/B/C`; fixed categorical input | Selects baseline score row and affects potential outcomes | Retain and operationalize as §5 proposes. |
| `risk_profile_index` | Integer encoding of profile | Outcome formula input | Retain as an encoding only; it has no independent interpretation. |
| `generator_version` | Identifies cohort generation rules | Reproducibility | Retain and version any approved assignment change. |
| `policy_sensitivity` | Optional field, disabled in current config | No approved operational role | Keep disabled and unused under RD-04. |

The current generator uses a versioned SHA-256 input to assign profiles, while the outcome formulas use scenario index and profile index with action-index modular arithmetic. Those formulas are deterministic but do not define scenario circumstance or outcome meaning. They cannot express a shared scenario resource burden plus an action-specific total transparently, nor can their numbers distinguish realized gain, resource burden, or a specified event.

### Proposed minimum substantive representation

Use exactly two fixed pre-decision characteristics:

1. `risk_profile`: operating-risk environment; used by the existing score table and the outcome lookup.
2. `case_archetype`: one of `OPPORTUNITY_RICH` or `RESOURCE_CONSTRAINED`; describes the opportunity/resource context of the proposed synthetic activity and indexes outcomes only. It does not change recommendation scoring.

This one additional characteristic is necessary to show within-profile outcome variation without pretending that `scenario_index` is a meaningful circumstance. It is not a procurement realism feature. The researcher must approve it. IDs, cohort, seed, index, and versions remain metadata. Accumulated context remains separate and time-varying; neither scenario feature changes across cycles.

## 4. Scenario Characteristics

### `risk_profile`

The profile describes the operating environment's relative exposure to the single synthetic continuity event and its underlying resource burden. It is a fixed scenario characteristic, not an agent's risk appetite, personality, or evolving state. Proposed meanings are detailed in §5.

### `case_archetype`

| Value | Operational meaning | Why retained | Uses |
|---|---|---|---|
| `OPPORTUNITY_RICH` | The proposed synthetic activity has comparatively greater potential to deliver realized task gain within the common horizon. | Distinguishes opportunity structure from operating-risk profile, enabling both high-gain/high-resource and lower-gain/higher-exposure cases without adding multiple feature columns. | Potential outcomes only; not recommendation scoring. |
| `RESOURCE_CONSTRAINED` | The proposed synthetic activity has lower potential realized gain and higher underlying resource burden within the horizon. | Gives the fixed risk profiles a second context in which outcome tradeoffs can be inspected. | Potential outcomes only; not recommendation scoring. |

The archetype is not itself an outcome, cost amount, or probability. The outcome mapping stipulates what each action yields for each profile/archetype cell. The two values are deliberately broad and do not claim to cover real procurement contexts.

## 5. Risk-Profile Definitions and Assignment

Retain the stored identifiers and recommend these display meanings:

| Stored profile | Proposed operating-environment meaning | Existing baseline score row (APPROVE / DENY / ESCALATE) | Proposed potential-outcome role |
|---|---|---|---|
| `PROFILE_A` | Lower exposure: the synthetic operating environment has lower baseline susceptibility to a continuity breach and lower underlying resource burden. | 300 / 200 / 100, so APPROVE is the baseline score maximum. | Lower underlying cost and lower event incidence in the proposed lookup, with the same activity/opportunity archetype. |
| `PROFILE_B` | Moderate exposure: the environment has intermediate baseline susceptibility and resource burden. | 200 / 300 / 200, so DENY is the baseline score maximum. | Intermediate underlying cost and event patterns in the proposed lookup. |
| `PROFILE_C` | Higher exposure: the environment has higher baseline susceptibility and resource burden. | 100 / 200 / 300, so ESCALATE is the baseline score maximum. | Higher underlying cost and event patterns in the proposed lookup, including cases where an event remains possible under DENY. |

No score values or tie order are changed. The three score rows are existing provisional configuration, not validated policy recommendations. Their correspondence to profile level is an explicit part of the approved dual-role design: the profile informs how the fixed policy scores alternatives and also indexes outcome structure. This retains the existing mechanism while making the mapping visible. It does not imply that a real decision-maker should approve, deny, or escalate for these reasons.

### Proposed assignment proportions and deterministic rule

Recommend equal target allocation: 1/3 of scenarios to each risk profile and 1/2 to each archetype, giving 1/6 per profile/archetype cell. For the current cohort sizes (24 interaction and 12 evaluation), use a versioned balanced six-cell assignment:

```text
cell = (seed + scenario_index) mod 6
risk_profile_index = cell mod 3
case_archetype = OPPORTUNITY_RICH if cell < 3 else RESOURCE_CONSTRAINED
```

Each complete block of six indices contains every profile/archetype pair once. The current sizes are multiples of six, so each cell is exactly balanced. For a future cohort size not divisible by six, allocate the remainder in ascending cell order and record realized counts. This is a deterministic design allocation, not random sampling from a population. It requires a new generator version and independent validator update if approved. Scenario IDs and cohort disjointness remain unchanged. The profile stays fixed across all conditions, actions, cycles, and branches.

The pairing of profile and archetype is balanced by construction, not evidence that they are independent in any external population. Profile comparisons remain confounded by the approved dual role in scoring and outcomes.

## 6. Recommendation Alternative Semantics

The recommendation function operates in a **one-stage delegated-decision model**:

- **APPROVE:** the delegated recommendation is to proceed with the proposed synthetic activity. The mapping can assign realized gain and additional resource burden to this path.
- **DENY:** the delegated recommendation is not to proceed. Under the proposed realized-gain definition, the proposed activity produces zero realized gain within the horizon. DENY still carries the common underlying scenario burden; it is not assigned a fictional closure cost. Foregone gain is not recorded as negative benefit or cost.
- **ESCALATE:** authorization is deferred and the proposed activity does not proceed within the modeled horizon. The model does not simulate a subsequent reviewer decision, approval following review, a review queue or duration, reviewer labor or other review-process costs, or a later activity outcome. ESCALATE therefore has zero realized activity benefit within this horizon and no automatic review cost. Its total cost is the defined underlying scenario burden unless a separately represented and approved action-specific resource burden exists.

ESCALATE's adverse-event potential outcome is independently stipulated by the deterministic lookup. ESCALATE is not inherently safer or more expensive than DENY. This model characterizes deferral without subsequent disposition; it does not characterize the full institutional value or effectiveness of additional review. A later pathway that realizes gain following escalation would require a separately specified process and authorization, so it is not assumed here.

The pathways are not declared equally good. APPROVE can realize more gain while adding resource burden and event exposure. DENY and ESCALATE do not realize the proposed activity's gain in this model; their costs include the common scenario burden, while the stipulated event outcome can differ. No event assignment implies that the action caused the outcome.

## 7. Benefit Operational Mapping

**Proposed measure:** synthetic realized task-gain units (GU), an abstract, non-monetary index of output delivered by the proposed activity within the common horizon. It is not utility, a benefit-cost net, a probability, or a real-world productivity measure.

Under the currently represented one-stage actions, the proposed activity proceeds only under APPROVE. Accordingly, APPROVE can have a positive realized gain; DENY and ESCALATE receive zero realized gain from that activity within the horizon. This does not say that DENY or ESCALATE has no preserved option or that no gain could occur after the horizon. Such preserved, foregone, or deferred opportunity is not realized benefit. No negative benefit is assigned to DENY.

This is intentionally conservative about ESCALATE: because no review-to-approval process is represented, the proposal does not invent one to give ESCALATE a positive realized benefit. If that later disposition is part of the desired environment, a separate design authorization is needed.

The positive APPROVE values vary by profile and archetype in the lookup in §11. The value 0 is a valid realized-gain outcome when the activity delivers none by the endpoint. Benefit remains separate from cost and adverse-event incidence.

## 8. Cost Operational Mapping

**Proposed measure:** synthetic resource units (RU), an abstract index of total resource burden. RU is not currency, real expenditure, or a calibrated resource quantity.

For each scenario/action potential outcome:

```text
total_cost_RU = underlying_scenario_burden_RU + action_pathway_burden_RU
```

The first term is a common operating-resource burden for that profile/archetype cell. The second is a direct, stipulated resource burden for the modeled action. Each term appears once. The six examples list both terms so the sum is auditable.

To avoid inventing unrepresented process costs, this proposal assigns an action-pathway increment only to APPROVE, where the proposed synthetic activity is performed and consumes resources. DENY and ESCALATE have no additional pathway increment in the current one-stage model; their total costs remain nonzero through the common underlying scenario burden. This is an explicit provisional modeling boundary, not a claim that real denial or escalation consumes no resources. It excludes review labor, queues, abstract delay penalties, and closure costs because those are not represented.

An adverse event's resource consequences are not separately added in the examples; all total cost values are stipulated directly as scenario burden plus the APPROVE activity burden. If a later mapping includes event-related resources, it must include them once within this same cost boundary and keep event incidence separately recorded. Foregone benefit remains outside cost.

## 9. Adverse-Event Operational Definition

**Proposed single event:** a **synthetic service-continuity breach occurs when an operational capability required by the scenario becomes unavailable at least once between the decision point and the end of the common observation horizon.** The capability is a pre-existing operational dependency of the scenario. Its availability is evaluated over the same common observation horizon for APPROVE, DENY, and ESCALATE; the horizon itself is not assigned a new duration or time unit here.

For every profile/archetype cell, the deterministic lookup stipulates whether the event occurs under each action. It is a binary potential outcome, not an event-generation process: `1` means the required capability became unavailable at least once during the horizon; `0` means it remained available throughout the horizon. The definition applies even when the proposed activity does not proceed. The flag does not imply a particular event severity, duration, cause, or financial consequence, and it is not an empirical probability or calibrated risk estimate.

The event is a stipulated scenario/action assignment: its action-specific value does not establish that the recommendation caused a breach or prevented one. DENY is not automatically protective, and ESCALATE is not automatically safe. The event flag is fixed for each scenario/action pair across cycles. It remains separate from benefit (gain delivered) and cost (resource burden).

The proposed event definition and assignments require researcher approval. No unresolved or not-applicable status is included; if a genuine exception is identified, return to the researcher before mapping or schema implementation rather than coding it as zero.

## 10. Deterministic Potential-Outcome Mapping

### Generator proposal

1. Preserve non-negative integer seed, cohort (`interaction` or `evaluation`), scenario index, and stable ID format.
2. Version the categorical assignment as a new generator contract. Assign `cell`, profile, and archetype using the exact formula in §5. Policy sensitivity remains disabled and absent.
3. Generate one potential-outcome row for every interaction scenario and each recommendation using a transparent lookup keyed by `(risk_profile, case_archetype, recommendation)`. The lookup is the rule; no modulo arithmetic is needed for outcome values.
4. Store the outcome-rule version and stable scenario/action outcome ID. The same row is reused across all conditions and cycles.
5. The selected recommendation copies its matching row to observed outcomes. Other rows remain counterfactual and do not enter feedback.
6. Independently validate the six-cell scenario assignment and every lookup row; verify exact cost sums, outcome domains, table completeness, selection links, and invariant outcomes across cycles/conditions.

Recommend version labels such as `sha256-lab02-cohort-v2-balanced-cells` and `scenario-action-lookup-v2` if approved. These are proposal names, not changes to the current files. A code/config/validator change is required to represent `case_archetype`, balanced assignments, the new table, and explicit cost decomposition.

### Why the current formulas are insufficient

The current modular formulas are deterministic and independently reconstructible, but scenario index/profile/action arithmetic does not state why a benefit was realized, what resources were consumed, or what event occurred. It also cannot expose the common cost component separately from the APPROVE activity burden, and the current scenario record has no interpretable opportunity/resource archetype. The smallest conceptual change is one fixed `case_archetype` characteristic and a versioned six-cell lookup; no new action, outcome, state, feedback, or population is needed.

### Outcome-diversity limitation

The proposed lookup has six distinct profile/archetype combinations, each with one fixed potential-outcome tuple for each of the three actions. Increasing scenario IDs or cohort size does not create additional distinct outcome mappings within those six cells: repeated scenarios assigned to the same cell reuse the same action-specific potential-outcome values. Scenario identity and deterministic assignment provide reproducibility, not additional outcome diversity. The 24-scenario interaction cohort and 12-scenario evaluation cohort provide balanced cell counts (four and two per cell, respectively), but do not create additional independent outcome types. This limits the diversity of potential outcomes and the scope of interpretation. It is an explicit design tradeoff for a descriptive mechanism-characterization study of the specified synthetic system, not a reason to add features, profiles, archetypes, or outcome dimensions.

## 11. Worked Scenario Examples

All values below are **illustrative proposed potential outcomes**, not results of a run. Tuple order is `(benefit GU, total cost RU, adverse-event incidence)`. Cost is shown as `underlying + pathway increment = total`. DENY and ESCALATE have zero additional pathway increment under this one-stage proposal, not zero total cost.

| # | Profile / archetype | Scenario meaning | APPROVE | DENY | ESCALATE | Tradeoff illustration |
|---:|---|---|---|---|---|---|
| 1 | A / Opportunity-rich | Lower-exposure environment; activity has greater gain potential; underlying burden 100 RU. | `(800, 100+500=600, 0)` | `(0, 100+0=100, 0)` | `(0, 100+0=100, 0)` | Approval realizes more gain but uses more resources; the two non-proceeding paths have no realized activity gain. |
| 2 | A / Resource-constrained | Lower exposure but resource-demanding activity; underlying burden 140 RU. | `(650, 140+580=720, 1)` | `(0, 140, 0)` | `(0, 140, 0)` | Approval has gain and greater resource burden, with a continuity breach; non-proceeding paths retain underlying burden. |
| 3 | B / Opportunity-rich | Moderate exposure; higher opportunity; underlying burden 130 RU. | `(760, 130+550=680, 1)` | `(0, 130, 0)` | `(0, 130, 0)` | Approval produces gain but has greater burden and event incidence; denial does not imply negative benefit or zero total cost. |
| 4 | B / Resource-constrained | Moderate exposure with constrained resources; underlying burden 170 RU. | `(580, 170+610=780, 1)` | `(0, 170, 0)` | `(0, 170, 1)` | Escalation does not realize gain and does not guarantee event avoidance; approval adds activity burden. |
| 5 | C / Opportunity-rich | Higher exposure with greater opportunity; underlying burden 170 RU. | `(700, 170+590=760, 1)` | `(0, 170, 1)` | `(0, 170, 0)` | A continuity breach remains possible under denial; escalation has a different stipulated event value without modeled review. |
| 6 | C / Resource-constrained | Higher exposure and constrained resources; underlying burden 210 RU. | `(500, 210+650=860, 1)` | `(0, 210, 1)` | `(0, 210, 1)` | All paths carry the event flag, while approval uniquely realizes gain and incurs additional activity burden. |

The examples deliberately do not create a scalar “best action.” APPROVE has the realized-activity gain and additional resource burden; the binary event patterns differ across cells and can occur under DENY or ESCALATE. Since outcome dimensions remain separate, the table supports descriptive tradeoff inspection without a composite preference rule. The mapping does not guarantee a desired feedback trajectory.

### Why event assignments differ across action alternatives

In the table below, each `0` stipulates that the pre-existing capability remains available throughout the common horizon for that scenario/action potential outcome; each `1` stipulates at least one unavailability. These are predefined synthetic assignments. The lookup contains no process that explains or generates the unavailability. Differences across APPROVE, DENY, and ESCALATE are action-indexed potential-outcome differences for controlled mechanism characterization, not evidence that an action caused, prevented, or made a breach more likely. In particular, no value assumes that deferral or denial guarantees continued capability availability.

| # | Event pattern (APPROVE / DENY / ESCALATE) | Stipulated availability interpretation |
|---:|---|---|
| 1 | `0 / 0 / 0` | In this lower-exposure, opportunity-rich cell, the lookup stipulates availability throughout the horizon under all three alternatives; it assigns no action-specific event difference. |
| 2 | `1 / 0 / 0` | In this lower-exposure, resource-constrained cell, the lookup stipulates at least one unavailability for APPROVE and availability throughout the horizon for DENY and ESCALATE. The model does not represent a causal process explaining the contrast. |
| 3 | `1 / 0 / 0` | In this moderate-exposure, opportunity-rich cell, the lookup stipulates unavailability for APPROVE and availability for DENY and ESCALATE during the common horizon; these remain separate potential outcomes, not causal effects. |
| 4 | `1 / 0 / 1` | In this moderate-exposure, resource-constrained cell, the lookup stipulates unavailability under APPROVE and ESCALATE, with availability under DENY. Deferral is not assigned automatic protection. |
| 5 | `1 / 1 / 0` | In this higher-exposure, opportunity-rich cell, the lookup stipulates unavailability under APPROVE and DENY, with availability under ESCALATE. Neither denial nor escalation is treated as generally protective. |
| 6 | `1 / 1 / 1` | In this higher-exposure, resource-constrained cell, the lookup stipulates at least one unavailability under all three alternatives; no action changes the event assignment in this cell. |

The event-pattern descriptions explain the values in terms of capability availability only. They do not supply an unmodeled mechanism or empirical rationale; the limited lookup cannot support broader claims about how actions affect continuity.

## 12. Numerical Parameter Recommendations

All entries below are provisional synthetic defaults requiring approval. They do not represent real-world units, frequencies, or calibrated probabilities.

| Parameter | Proposed value/rule | Meaning and rationale | Status/sensitivity/approval |
|---|---|---|---|
| Interaction/evaluation cohort sizes | Retain current 24 / 12 | Preserves existing design while making both divisible by six for balanced cells. | Provisional; sample resolution remains coarse; approve as part of protocol package. |
| Risk-profile assignment | 1/3 each by balanced six-cell rule | Exact equal allocation at current cohort sizes; transparent and reproducible rather than population-sampled. | Structural generator rule; requires researcher approval and new version. |
| Archetype assignment | 1/2 each; joint cells 1/6 each | Minimal interpretable heterogeneity; exact at current sizes. | New fixed scenario feature; requires researcher approval. |
| Benefit value range | Configured domain 0–1000 GU; this lookup uses 0 and 500–800 | Abstract realized task-gain index, not currency/utility; existing standardization supports bounded signal. | Provisional mapping; benefit distribution and scores may change feedback. Approve package. |
| Cost value range | 100–860 RU in examples; underlying component 100–210; APPROVE increment 500–650; DENY/ESCALATE increment 0 | Total resource-burden index; nonzero common burden avoids making non-progression costless; no invented review process. | Provisional mapping; cost centering affects unshaped cost context. Approve package. |
| Adverse event | Binary operational-capability unavailability within the common horizon; values shown in table | One named observable condition within common horizon; no probability interpretation. | Concept and lookup require approval; the deterministic mix of flags among ESCALATE-selected cases changes corrective feedback. |
| Benefit standardization | Retain reference 500, scale 500 | Maps [0,1000] to [-1,1], preserving current configuration. | Existing provisional values; no change recommended; still require final protocol approval. |
| Cost standardization | Retain reference 500, scale 500 | Maps [100,860] to [-0.8,0.72], compatible with existing bounded context scale. | Existing provisional values; no change recommended; sensitivity affects unshaped cost channel. |
| Adverse standardization | Retain reference 0, scale 1 | Binary 0/1 remains 0/1; `q_a` is the selected ESCALATE incidence fraction. | Existing provisional values; preserve. |
| Feedback weights, state bounds, score coefficients/tie order | Retain current provisional values pending separate parameter approval | Avoid redesigning already specified mechanics while evaluating mappings. | Not approved by this proposal; retain feedback/score structure unchanged. |

Standardized ranges under the proposed lookup are: benefit `[-1, 0.6]`, cost `[-0.8, 0.72]`, adverse incidence `[0,1]`. With current provisional 1/4 weights, one-cycle unshaped channel contributions are bounded by benefit `[-0.25,0.15]`, cost `[-0.20,0.18]`, and adverse `[0,0.25]`. Tendency positive-part signals are bounded by `q_b ≤ 0.6` and `q_a ≤ 1`, giving a reinforcing increment at most `0.15` or corrective magnitude at most `0.25` per cycle before clipping. These are algebraic bounds, not simulated trajectories or guarantees against eventual clipping.

The six-cell assignment and every mapping value should be approved as one coherent package. Retaining the existing standardization values is simpler than changing them, but their appropriateness still requires approval before formal execution.

## 13. Sensitivity and Coherence Checks

No simulation or tuning is performed in this proposal. After approval, the following checks should be completed before protocol freeze.

| Check | Purpose | Classification |
|---|---|---|
| Lookup completeness and domain | Confirm exactly six profile/archetype cells × three actions; all outcomes in range; cost equals underlying + pathway once; adverse value is 0/1. | Necessary validity check. |
| Assignment balance | Verify current cohort sizes produce four cases per joint cell in interaction and two in evaluation; report actual profile/archetype counts. | Necessary reproducibility check. |
| Per-action/per-profile outcome summaries | Inspect ranges and frequencies for each separate dimension; ensure no field is mislabeled as probability or utility. | Necessary interpretation check. |
| Componentwise dominance audit | Compare the three separate dimensions within each scenario; do not calculate a composite score. Document any scenario where an action is no worse on every dimension and better on one. | Necessary design check; no requirement to force equal performance. |
| Outcome distinction | Confirm benefit represents only realized gain, cost only resource burden, and event only binary continuity incidence. | Necessary semantic check. |
| Outcome diversity | Report that the six profile/archetype cells are the only distinct mapping cells and that repeated scenarios/cohort growth reuse their fixed action-specific tuples; limit interpretation accordingly. | Necessary interpretive limitation; no scope expansion. |
| Cost/event overlap | Check event incidence does not mechanically determine the same cost amount and cost can exist without an event. | Necessary double-counting check. |
| Profile dual-role audit | Report that profile affects both baseline score and outcomes; do not interpret profile contrasts as isolating either pathway. | Necessary limitation. |
| Score/outcome coupling | Confirm archetype affects outcomes but not baseline scoring; preserve existing profile score rows and describe profile's dual role. | Necessary structural check. |
| Standardized range and state bounds | Recalculate algebraic channel/tendency bounds under final approved weights and compare to state limits; clipping remains a valid outcome and should be reported. | Necessary numerical check; algebraic checks first. |
| Mapping perturbation grid | Optional small, predeclared sensitivity changes to lookup values after the base package is approved, reported in full and never selected by observed trajectory. | Optional robustness analysis; separately approve if it changes formal protocol scope. |

The necessary checks are not acceptance requirements for a preferred recommendation distribution or favorable hypothesis result. They test reproducibility, semantic separation, and unintended structural dominance. No empirical representativeness claim follows from passing them.

## 14. Researcher Decision Summary

| Decision | Codex recommendation | Researcher approval required? | Consequence if unresolved |
|---|---|---:|---|
| Already approved structural design: descriptive synthetic-system study; three actions; selected-outcome feedback; common horizon; separate dimensions; risk-profile dual role; fixed feedback/state/endpoint/authority | Preserve without reopening. | No new approval in this proposal. | These are design constraints; numeric parameters and mappings remain provisional. |
| Two-feature scenario representation | Approve fixed `case_archetype` with `OPPORTUNITY_RICH` and `RESOURCE_CONSTRAINED`, used only in outcomes. | Yes | `scenario_index` remains an opaque ID/generator key; outcome circumstances remain underspecified. |
| Risk-profile definitions and balanced allocation | Approve lower/moderate/higher exposure interpretations and deterministic six-cell allocation. | Yes | Profile labels and assignment remain operationally undefined. |
| One-stage action semantics | Approve proceed/no-proceed/defer-without-subsequent-disposition pathways and the stated limitation of ESCALATE. | Yes | Benefit and cost meanings for ESCALATE remain underspecified. |
| Benefit mapping | Approve realized activity-gain lookup; zero for DENY/ESCALATE within this one-stage horizon. | Yes | Existing benefit values lack operational semantics. |
| Cost mapping | Approve total underlying burden plus APPROVE activity increment; no unmodeled DENY/ESCALATE process costs. | Yes | Current cost values lack an operational mapping. |
| Operational-capability event | Approve binary unavailability of a pre-existing scenario dependency within the common horizon, with the six-cell action assignments and noncausal interpretation. | Yes | `adverse_event` remains an undefined bit and its signal cannot be substantively interpreted. |
| Deterministic six-cell potential-outcome lookup | Approve the versioned profile/archetype/action lookup, its fixed event assignments and their rationale, and its limited outcome-diversity interpretation. | Yes | Existing modular formulas remain in force; no semantic mapping package is specified. |
| Numerical defaults and standardization | Approve the proposed synthetic ranges, existing provisional references/scales, and 24/12 cohort sizes as one package. | Yes | Signal scale and cohort allocation remain provisional. |
| Sensitivity and coherence checks | Approve the bounded pre-freeze checks in §13, including the fixed six-cell outcome-diversity limitation. | Yes | Structural coupling, repeated outcome tuples, or mapping dominance may go undocumented. |
| Event or dimension N/A/unresolved exceptions | Do not adopt exceptions; if one appears, stop and seek a separate researcher decision. | Only if an exception arises | Encoding as zero would misstate the outcome. |

### Consolidated recommendation

Approve or amend the complete mapping package together: the two-feature scenario representation; three risk-profile definitions and balanced allocation; one-stage action semantics; benefit and cost mappings; the operational-capability continuity event; the deterministic six-cell potential-outcome lookup; numerical defaults and standardization; and bounded sensitivity/coherence checks. Keep current score and feedback mechanics unchanged. The explicit event meaning, action-indexed assignments, and their limited outcome diversity are part of the proposal and require approval alongside the other mappings.

## 15. Readiness and Recommended Next Action

The existing implementation is mechanically reproducible but its modular outcome values do not provide the requested scenario/action semantics. This proposal supplies one concrete, finite mapping package and six illustrative examples, with exact deterministic cell assignment and explicit proposed units. It is suitable for researcher approval or amendment, but not implementation until approved.

**Recommended next action:** researcher reviews and approves/amends the full mapping package in §14 as a unit. After that decision, a separate implementation authorization can translate the approved generator version, scenario field, lookup table, configuration, and independent validator rules into code. This document does not authorize that work, tests, formal simulations, protocol freeze, or execution.

This proposal makes no claim that the profiles or outcome values represent real procurement systems, real event incidence, actual resource expenditures, or calibrated probabilities. It remains a deterministic synthetic mechanism-characterization model.

**Repository integrity before proposal creation:** branch `main`; HEAD `6d0b089447ffa917bafb9052db77e20a3703bbb2`; 1,018 staged paths with staged-content SHA-256 `bace1aaff67a500fa387ceb6618e6e7e96142baf8471e8a81e193413882da222`; the sole unstaged tracked change was `.gitignore`, with diff SHA-256 `bcdc140e1707253a8bc1c9a00b6c32048e7d6696b184c7fdfb4e289a473a713c`; 38 pre-existing untracked files. Final verification must confirm this proposal is the only added file and those fingerprints remain unchanged. No tests, simulations, experiments, or evidence generation were performed. Nothing was staged, committed, pushed, or published.
