# Lab 02: Researcher Decision Record 10
## Consolidated Approval of Operational Scenario and Outcome Mapping Package

**Status:** Researcher-approved operational scenario and outcome mapping package. This decision records approval of [Operational Scenario and Outcome Mapping Proposal 13](operational-scenario-outcome-mapping-proposal-13.md) as written. It is documentation-only and does not authorize implementation, testing, simulation, protocol freeze, or experimental execution.

This record supplements Researcher Decision Records 02–09. It resolves the operational scenario and outcome mapping package described below; it does not supersede or revise the previously approved study architecture or authorization boundaries.

## 1. Decision

The researcher approves Proposal 13 as written, including its scenario representation, risk-profile definitions and assignment, one-stage recommendation semantics, separate benefit/cost/event mappings, deterministic potential-outcome lookup, numerical defaults and standardization, cohort sizes, bounded sensitivity and coherence checks, and stated interpretive limitations.

The approved package is a fixed, deterministic synthetic specification for descriptive mechanism characterization. Its values are not empirical quantities, calibrated probabilities, or evidence about real operational systems. Approval of the specification does not mean that it has been implemented or executed.

## 2. Approved Scenario Representation and Risk Profiles

### 2.1 Fixed scenario characteristics

Each scenario has exactly two fixed pre-decision characteristics:

- `risk_profile`, one of `PROFILE_A`, `PROFILE_B`, or `PROFILE_C`.
- `case_archetype`, either `OPPORTUNITY_RICH` or `RESOURCE_CONSTRAINED`.

The archetype indexes potential outcomes only. It does not change recommendation scoring. Both characteristics remain fixed across conditions, action alternatives, cycles, and evaluation branches. Other fields such as seed, cohort, scenario index, and scenario ID serve as identification or reproducibility metadata, not additional substantive scenario features.

### 2.2 Risk-profile interpretations and score rows

The approved operating-exposure interpretations are:

| Profile | Approved interpretation | Existing baseline score row (APPROVE / DENY / ESCALATE) |
|---|---|---:|
| `PROFILE_A` | Lower operating exposure and lower underlying resource burden. | 300 / 200 / 100 |
| `PROFILE_B` | Moderate operating exposure and intermediate underlying resource burden. | 200 / 300 / 200 |
| `PROFILE_C` | Higher operating exposure and higher underlying resource burden. | 100 / 200 / 300 |

The existing score rows and tie order remain unchanged. This decision does not validate the rows as real-world or normative policy recommendations, nor change score coefficients. Risk profile retains its approved dual role in baseline scoring and potential-outcome mapping. Therefore, profile comparisons cannot isolate recommendation-preference effects from potential-outcome-mapping effects.

### 2.3 Balanced six-cell assignment and generator version

The researcher approves equal allocation across the three profiles and two archetypes, with one sixth of scenarios assigned to each joint cell. The deterministic assignment is:

```text
cell = (seed + scenario_index) mod 6
risk_profile_index = cell mod 3
case_archetype = OPPORTUNITY_RICH if cell < 3 else RESOURCE_CONSTRAINED
```

For the approved interaction cohort of 24 and evaluation cohort of 12, this yields four interaction scenarios and two evaluation scenarios per joint cell. This is a deterministic design allocation, not random sampling from a population. The categorical assignment is to be implemented under a new, versioned generator contract, such as the proposal's `sha256-lab02-cohort-v2-balanced-cells`; the version label does not imply that implementation has occurred. The archetype affects outcomes only.

## 3. Approved One-Stage Recommendation Semantics

The recommendation function operates as a one-stage delegated-decision model:

- **APPROVE:** the proposed synthetic activity proceeds.
- **DENY:** the proposed activity does not proceed.
- **ESCALATE:** authorization is deferred and the proposed activity does not proceed within the modeled horizon.

ESCALATE is terminal deferral for this model. It does not include a subsequent review or reviewer decision, later disposition or approval, a review queue or duration, reviewer labor, review-process cost, or a later activity outcome. ESCALATE therefore receives zero realized activity benefit within the horizon and no automatic review cost. Its total cost is the defined underlying scenario burden unless an explicitly represented and approved action-specific burden applies. Its event value is independently stipulated by the outcome lookup. ESCALATE is not assumed to be inherently safer or more expensive than DENY. The model does not characterize the full institutional value or effectiveness of additional review.

## 4. Approved Outcome Definitions and Accounting

Benefit, cost, and adverse-event incidence remain distinct outcome dimensions. They are not combined into composite utility, net benefit, or net risk.

### 4.1 Benefit

Benefit is synthetic realized task-gain units (GU) delivered by the proposed activity within the common observation horizon. It is an abstract, non-monetary index, not utility or a real-world productivity measure. The approved lookup assigns zero realized activity gain to DENY and ESCALATE under the one-stage model. Preserved, foregone, or deferred opportunity is not realized benefit and is not recorded as negative benefit.

### 4.2 Cost

Cost is synthetic resource units (RU), representing total resource burden incurred by the scenario/action pathway within the common horizon:

```text
total_cost_RU = underlying_scenario_burden_RU + action_pathway_burden_RU
```

The six approved decompositions are recorded in §5. DENY and ESCALATE have no additional action-pathway increment in this model; their total cost is the underlying scenario burden. This modeling choice does not imply that real denial or escalation consumes no resources. No unmodeled review cost, delay penalty, or closure cost is added.

### 4.3 Binary operational-capability continuity event

A **synthetic service-continuity breach** occurs when a pre-existing operational capability required by the scenario becomes unavailable at least once between the decision point and the end of the common observation horizon. For each action-specific potential outcome, `1` means at least one such unavailability occurred and `0` means the capability remained available throughout the horizon.

The event is a stipulated binary potential outcome, not an event-generation mechanism, an empirical probability, or a calibrated risk estimate. Its action-indexed values do not establish that an action caused, prevented, or made an event more likely. DENY and ESCALATE are not assumed to be protective. The event remains separate from benefit and cost and implies no particular severity, duration, cause, or financial consequence. This is an accepted design choice, not an unresolved objection.

## 5. Approved Deterministic Potential-Outcome Lookup

The lookup is keyed by `(risk_profile, case_archetype, recommendation)`. In the table, each action cell is `(benefit GU, total cost RU, adverse-event incidence)`. Cost decompositions are shown in full. All six scenario/action mappings below are approved exactly as specified in Proposal 13.

| Profile / archetype | APPROVE | DENY | ESCALATE |
|---|---|---|---|
| `PROFILE_A` / `OPPORTUNITY_RICH` | `(800, 100+500=600, 0)` | `(0, 100+0=100, 0)` | `(0, 100+0=100, 0)` |
| `PROFILE_A` / `RESOURCE_CONSTRAINED` | `(650, 140+580=720, 1)` | `(0, 140+0=140, 0)` | `(0, 140+0=140, 0)` |
| `PROFILE_B` / `OPPORTUNITY_RICH` | `(760, 130+550=680, 1)` | `(0, 130+0=130, 0)` | `(0, 130+0=130, 0)` |
| `PROFILE_B` / `RESOURCE_CONSTRAINED` | `(580, 170+610=780, 1)` | `(0, 170+0=170, 0)` | `(0, 170+0=170, 1)` |
| `PROFILE_C` / `OPPORTUNITY_RICH` | `(700, 170+590=760, 1)` | `(0, 170+0=170, 1)` | `(0, 170+0=170, 0)` |
| `PROFILE_C` / `RESOURCE_CONSTRAINED` | `(500, 210+650=860, 1)` | `(0, 210+0=210, 1)` | `(0, 210+0=210, 1)` |

For each interaction scenario, all three potential outcomes are fixed by this lookup. Only the outcome for the selected action becomes observed and enters feedback; the other action outcomes remain counterfactual and do not enter feedback or state transitions. The same scenario/action potential outcome is reused across cycles and conditions. Selection does not establish that the recommendation caused the outcome.

The six profile/archetype cells are the only distinct outcome-mapping cells. Repeated scenarios, additional scenario IDs, or larger cohorts reuse the same action-specific potential-outcome values within each cell and do not create additional distinct outcome types. The 24/12 cohorts provide balanced cell counts, not additional outcome diversity. This limits the scope of interpretation and is an accepted design tradeoff for the specified descriptive mechanism-characterization study.

## 6. Approved Numerical Defaults and Standardization

The researcher approves these synthetic study defaults as documented in Proposal 13:

| Parameter | Approved value |
|---|---|
| Interaction cohort size | 24 |
| Evaluation cohort size | 12 |
| Joint profile/archetype allocation | 1/6 per cell; four interaction and two evaluation scenarios per cell at the approved cohort sizes |
| Benefit domain | Configured domain 0–1000 GU; lookup uses 0 and 500–800 GU |
| Cost values | 100–860 RU total; underlying burden 100–210 RU; APPROVE pathway increment 500–650 RU; DENY/ESCALATE increment 0 RU |
| Adverse-event domain | Binary `{0,1}` within the common observation horizon |
| Benefit standardization | Reference 500 GU; scale 500 GU |
| Cost standardization | Reference 500 RU; scale 500 RU |
| Adverse-event standardization | Reference 0; scale 1 |

These are synthetic study parameters, not empirical quantities, real-world measurements, or calibrated probabilities. This approval does not change or newly approve feedback weights, state bounds, score coefficients, or tie order; their existing provisional status remains subject to the separate parameter decision process. The score rows reproduced in §2.2 remain unchanged.

## 7. Approved Bounded Sensitivity and Coherence Checks

The researcher approves the bounded checks listed in Proposal 13:

1. Verify lookup completeness, outcome domains, exact cost decomposition, and binary event values.
2. Verify deterministic assignment balance and report realized cell counts.
3. Summarize outcomes by action and profile without presenting values as probability or utility.
4. Conduct a componentwise dominance audit without composite utility or a scalar best-action score.
5. Verify semantic separation of realized benefit, total resource burden, and event incidence.
6. Report the six-cell outcome-diversity limitation and constrain interpretation accordingly.
7. Check cost/event overlap and prevent double-counting.
8. Document the dual role of risk profile and its interpretive limitation.
9. Verify that archetype affects outcomes but not recommendation scoring and that the fixed profile score rows are preserved.
10. Recalculate standardized ranges and compare algebraic update bounds with state bounds; report clipping as an outcome where it occurs.

The optional mapping-perturbation grid in Proposal 13 is not automatically authorized as a protocol change. Any analysis beyond these approved bounded checks, or any protocol expansion, requires separate researcher authorization. The checks do not require a preferred recommendation distribution, favorable trajectory, or hypothesis result and do not establish real-world representativeness.

## 8. Accepted Interpretive Limitations

The researcher accepts the following as boundaries of this design:

1. Lab 02 characterizes a defined deterministic synthetic system; it does not establish real-world representativeness.
2. Risk profile has a dual role in baseline scoring and potential outcomes, so profile contrasts cannot isolate those effects.
3. Continuity-event assignments are stipulated potential outcomes, not causally generated events.
4. The six profile/archetype cells are the only distinct outcome-mapping cells; repeated scenarios and larger cohorts do not create additional distinct outcome types.
5. ESCALATE is terminal deferral within the modeled horizon, not a simulated review pathway.
6. Benefit, cost, and event incidence remain separate; no composite utility, net-benefit, or net-risk measure is introduced.
7. The experiment does not guarantee a particular recommendation distribution, feedback trajectory, or favorable result.

These are accepted design choices, not unresolved objections or reasons to expand the current model. The proposal's action-specific event assignments remain noncausal, do not imply empirical probabilities, and do not make DENY or ESCALATE protective by definition.

## 9. Relationship to Previously Approved Architecture

This decision preserves the approved architecture and boundaries in Researcher Decision Records 02–09. It does not reopen or change:

- The descriptive mechanism-characterization purpose.
- The five experimental conditions or four context channels.
- The approved outcome-initiated feedback equations.
- ESCALATE-only tendency-feedback eligibility, equal weighting, and support reporting.
- The primary endpoint and secondary mechanism measures.
- Recommendation-only delegated authority or the execution-disabled boundary.
- Independent validator requirements or the post-feedback branch architecture.

The approved decision specification must be represented consistently by any future implementation and independent validator, but this record itself makes no implementation or validation-code change.

## 10. Authorization and Next Gate

**Approved by this record:** the operational scenario and outcome mapping specification in Proposal 13 as written, including its bounded checks and accepted limitations.

**Not authorized by this record:** Python source changes; configuration changes; implementation of the new generator version or potential-outcome lookup; independent-validator or test changes; test execution; formal simulations or experimental execution; evidence generation; or protocol freeze.

A separate implementation authorization is required before translating this package into code. After implementation acceptance, the approved bounded sensitivity and coherence work may proceed within its stated limits. A separate protocol-freeze decision remains necessary after implementation acceptance and bounded sensitivity work. The optional mapping-perturbation grid and any analysis beyond the approved checks require separate researcher authorization.

This record closes the operational mapping decision and identifies bounded parameter-sensitivity work as the next research stage. It does not initiate that work or authorize another conceptual review. No implementation, test, simulation, formal experiment, evidence-generation activity, or protocol-freeze action was performed in creating this record.

## 11. Repository and Authorization Status

This record is documentation-only. Proposal 13 remains the approved specification and is not modified by this decision record. All pre-existing repository state is to be preserved. Nothing is to be staged, committed, pushed, or published.
