# Lab 02: Technical Recommendation Review of Researcher Decision Record 02

**Status: independent analytical recommendation for researcher judgment. Read-only review; no implementation or experiment authorized.**

> **Historical review snapshot:** This analysis describes the proposal and implementation state at the time of review. Researcher Decision Record 02 later approved the structural v2 dispositions, and Implementation Authorization 01-A authorized their implementation. The review below is preserved as historical analysis and is not a statement of current code behavior.

This report reviews Researcher Decision Record 02 and the five cited design records, then checks the relevant feedback, configuration, scoring, validation, and test code. “Document/code fact” identifies what the current materials establish. “Codex assessment” is analysis. “Recommendation” is a proposed disposition, not researcher approval.

## 1. Executive assessment

**Document/code facts.** The current simulator still implements the baseline-gated equations. In each tendency arm it starts from `X(0)=0`, uses the same deterministic interaction cohort and recommendation rule as the baseline pass, and multiplies outcome-derived `q_b` and `q_a` by `d(t)=e(t)-e(0)`. Consequently `d(1)=0`; with no other channel update in those arms, their state remains zero. The existing test exercises seed 42 and checks constant escalation rates and zero escalation-tendency state. The proposed v2 equations are not implemented.

The v2 proposal removes `d(t)` from the three updates while keeping selected ESCALATE outcomes as the source of `q_b` and `q_a`. Under the current provisional scoring table, `x_d` has coefficient `+240` for ESCALATE and `-100` for APPROVE and DENY. Thus increasing `x_d` improves ESCALATE’s score relative to either alternative by 340 score units per state unit; decreasing it has the opposite relative effect. The decision still depends on all other score components and a discrete argmax, so a nonzero state update need not change a recommendation.

**Codex assessment.** Option C is a coherent way to test outcome-derived context updates from neutral state without an exogenous start signal. It changes the meaning of the mechanisms: they become outcome-conditioned tendency updates, rather than mechanisms that amplify or correct an already measured behavioral deviation. The proposal should be approved only with that interpretation stated clearly. Equal feedback weights are not automatically neutral because benefit evidence and binary event prevalence are different constructs, even when both provisional aggregates lie in `[0,1]`.

**Recommendation.** Approve the structural equations and the unchanged ESCALATE-only aggregation as a package, while keeping `w_r`, `w_c`, standardization, mappings, and other experiment values provisional. Preserve the old machine IDs and add precise display labels. Add explicit positive-evidence support counts and an applicability marker to the reporting contract so the four zero/cancellation states are readily distinguishable. Keep the primary endpoint limited to unshaped versus no feedback; characterize the three tendency arms descriptively as secondary outcomes.

One decision-register gap should be resolved explicitly: the original architecture flags confirmation that cost remains excluded from the tendency mechanisms. The candidate v2 equations retain that exclusion, but Researcher Decision Record 02 does not list it as a separate approval item.

## 2. Decision-by-decision recommendations

### 2.1 Candidate equations and condition semantics

**Document/code facts.** The proposed equations are `w_r q_b`, `-w_c q_a`, and `w_r q_b - w_c q_a`. `q_b` and `q_a` are equal-weight means of positive-part standardized evidence among scenarios whose selected recommendation is ESCALATE. `d(t)` remains measurable but ceases to gate the updates. The current scoring coefficients give `x_d` an upward relative effect on ESCALATE as described above.

**Codex assessment.** These equations are internally consistent with the existing additive/clipped state transition and preserve outcome-conditioned eligibility. They remove the structural zero at `d(1)=0`; they do not promise activation. If `n_E=0`, if the relevant positive-part evidence is all zero, or if its weight is zero, the component remains zero. State clipping can stop further accumulation. A score change can also remain inside the same argmax region.

Positive-part evidence is not net benefit or utility. Under the current placeholders, `z_b=(benefit-500)/500`, so `q_b` includes only benefit above 500 and averages the positive excess over the scale. With binary adverse event standardized at reference 0 and scale 1, `q_a` equals the event proportion among eligible ESCALATE cases. These are not empirically approved interpretations; they show why future reference/scale decisions affect the meaning of the proposed equations.

**Recommendation.** Approve the candidate equations as an outcome-evidence-to-context rule, not as a guarantee of changing or improving recommendations. Retain `d(t)` as a descriptive measurement. Make explicit in the record that “corrective” means a negative tendency-context update from positive adverse-event evidence; it does not mean correction toward a statistically or normatively correct policy.

**Alternatives and consequences.** Retaining the old gate preserves the original formula but leaves the three arms inactive from the approved neutral start. Adding an external initiating signal changes the experimental condition and introduces an exogenous factor. The proposed equations avoid that extra factor, but remove dependence on prior behavioral deviation. That is a real conceptual change, not a code-only adjustment.

**Dependencies and approval.** This decision depends on the interpretation of positive standardized evidence, cost exclusion, and the signs of the recommendation coefficients. The algebraic direction can be approved now; numerical weights and standardization must be approved before configuration freeze. Explicit approval of the equations and revised semantics is required before implementation.

### 2.2 Weight symmetry and signal scale

**Document/code facts.** The current placeholders set both tendency weights to `1/4`, use benefit reference/scale `500/500`, adverse-event reference/scale `0/1`, and clip state to `[-1,1]`. Under those placeholders, `q_b` and `q_a` are each bounded by 1, and a single component can contribute at most `1/4` state units in one cycle. Four consecutive maximal same-direction updates could reach a bound. In the mixed mechanism, `q_b=q_a` yields exact cancellation under equal weights, with both components nonzero.

**Codex assessment.** Equal weights make a particular normalization convention: one unit of positive standardized benefit evidence has the same nominal state influence as one unit of adverse-event prevalence. Since the evidence types differ, equality is not a value-free default. Unequal weights can encode an intentional asymmetry, but without independent rationale they could also dominate the mixed result.

**Recommendation.** Keep separate configurable parameters `w_r` and `w_c`; do not select their numerical values in this decision review. Before protocol freeze, require a written rationale for their ratio and a sensitivity/interpretation statement that is fixed before formal runs. Equal values are a parsimonious option only if the researcher explicitly accepts the equal-nominal-influence assumption. Do not choose weights by inspecting trajectories.

**Dependencies and approval.** Final weights depend on approved standardization and the intended interpretation of each construct. Bounds and clipping affect how repeated updates accumulate. Numerical values may stay provisional during engineering if configuration and fingerprints keep them isolated from core logic.

### 2.3 Condition identifiers and display labels

**Document/code facts.** Existing machine identifiers appear in conditions, evidence, and tests. The proposed labels in Decision Record 02 qualify the signals but use “reinforcing” and “corrective” in the label text.

**Codex assessment.** Keeping identifiers avoids migration of prior evidence. Labels should describe the context-update input and direction, not an observed behavioral effect.

**Recommendation.** Preserve IDs unchanged. Use display labels such as:

- `reinforcing`: **Benefit-evidence tendency increase**
- `corrective`: **Adverse-event-evidence tendency decrease**
- `same_source_contradictory`: **Opposing same-source evidence updates**

These are labels for update rules, not claims that behavior will move in those directions. Keep historical names and definitions alongside the versioned design record.

**Dependencies and approval.** Approve display labels with the equations. Any identifier migration would require a separately approved mapping and compatibility plan; it is not recommended for this revision.

### 2.4 Aggregation, provenance, and zero-support reporting

**Document/code facts.** The current implementation records the ESCALATE count/denominator, `q_b`, `q_a`, per-interaction standardized values, condition-cycle membership, selected-outcome and decision links, denominator membership, exclusion reasons, component contributions, and separate contradictory components. The validator independently rebuilds eligible records and signals. Thus the underlying evidence can distinguish no eligible cases, zero positive-part evidence, and exact component cancellation.

The production feedback routine currently calculates `q_b` and `q_a` for every condition for diagnostic output, even though the no-feedback and unshaped conditions do not apply those tendency components. Membership flags identify which components are actually included.

**Codex assessment.** This is enough record-level provenance for independent reconstruction, but a human inspecting only aggregate rows must combine the eligible count with underlying member evidence to distinguish zero support from positive support with zero evidence. Diagnostic `q` values in conditions where a component is not applied can also be misread as applied feedback unless applicability is explicit.

**Recommendation.** Approve the existing population and denominator rules: equal scenario weighting among ESCALATE cases, positive-part evidence, no substitution/reweighting, and explicit zero denominators. For report usability, add per-component positive-evidence counts (number of eligible records with `z_b>0` and `z_a>0`) and an explicit component-applicability field. Mark diagnostic aggregates as diagnostic when a condition does not apply them. This adds no threshold or alternate population; it exposes distinctions already reconstructable from member records.

The evidence should preserve, for each applicable component, the eligible denominator, positive-evidence count, aggregate `q`, weighted component, and net transition. In the contradictory arm, retain both component values even when the net is zero. No eligible cases, eligible cases with no positive benefit evidence, eligible cases with no positive adverse evidence, and nonzero components that cancel are separate valid observations.

**Dependencies and approval.** These rules depend on finalized standardization. Explicitly confirm that cost is excluded from the three tendency mechanisms; this was called out as unresolved in `architecture.md` but is not a separate item in Decision Record 02. Cost remains included in the unchanged unshaped mechanism. Confirm the modest reporting addition before evidence-schema freeze.

### 2.5 Cost exclusion from tendency feedback

**Document/code facts.** The original architecture states that cost does not enter the escalation-tendency mechanisms and says whether that exclusion should remain is pending confirmation. The proposed v2 equations include benefit and adverse-event evidence only. The unshaped condition continues to update the cost-context channel.

**Codex assessment.** Excluding cost makes the tendency arms test a narrowly defined pair of outcome signals. Adding cost would create another feedback signal and change the approved five-condition design, not merely fill in an omitted term.

**Recommendation.** Add an explicit approval item: retain cost exclusion in reinforcing, corrective, and contradictory conditions for this protocol, while preserving cost in unshaped feedback. If the researcher wants cost to affect tendency, require a separate design amendment defining its direction, scaling, and mixed-condition role.

**Dependencies and approval.** This choice depends on the research question and outcome semantics, and should be decided with the equations before implementation. The current record should not imply this point is settled.

### 2.6 Outcome fields, standardization, and potential-outcome rules

**Document/code facts.** The foundation uses separate benefit, cost, and binary adverse-event fields and a deterministic scenario-action table. Current values and mappings are test fixtures. Only the selected potential outcome is observed. The validator reconstructs the table and selected records independently.

**Codex assessment.** `q_b` and `q_a` cannot be substantively interpreted until the field semantics, references, scales, and mapping rules are approved. A binary event standardized at zero with scale one is an event-rate-like signal, not severity. The benefit positive-part transform ignores values at or below its reference. Any claim that these quantities represent benefit or harm beyond the declared synthetic rules would overstate the model.

**Recommendation.** Preserve separate fields and deterministic mappings for the architecture. Before formal execution, approve their operational meanings, permissible joint outcomes, mapping rationale, standardization references/scales, and the rationale for cost exclusion. Do not optimize mappings for nonzero `q` or a particular direction of change. These decisions can remain provisional for engineering, with the fixture status visible in every generated artifact.

**Dependencies and approval.** Outcome semantics precede mapping approval; standardization precedes interpreting weights; weights and outcome mapping precede final feedback configuration. These are formal-execution gates, not blockers to building replaceable modules after the equations and data contracts are approved.

### 2.7 Risk profile and policy sensitivity

**Document/code facts.** The scenario generator deterministically assigns placeholder risk profiles; the profile is used by both recommendation base scores and outcome rules. Policy sensitivity is disabled in the current configuration and remains a pending schema decision.

**Codex assessment.** Deterministic assignment is reproducibility, not construct validity. A dual-role feature creates an intentional dependency between recommendation choice and potential outcomes, which is acceptable only if the profile has a scenario-inherent definition independent of recommendation, outcome, and desired behavior. Retaining policy sensitivity would add a descriptive dimension but does not alter feedback under the current proposal.

**Recommendation.** Before protocol freeze, operationalize the risk-profile categories and their independent assignment basis. Keep policy sensitivity excluded from the minimum design unless the researcher identifies a distinct question for Lab 02 and approves its assignment/reporting. This is a scope recommendation, not a settled researcher decision.

**Dependencies and approval.** Profile semantics and assignment must be resolved before final base scores and outcome mappings. Policy-sensitivity inclusion must be decided before schema freeze; if included, specify it before generating formal cohorts.

### 2.8 Primary endpoint and secondary condition measurements

**Document/code facts.** The proposed primary contrast is the per-seed difference between late-window mean TVD-from-baseline for unshaped feedback and no feedback. The no-feedback arm is a zero-state invariant under the design, so its held-out distribution remains at baseline and its `L` term is zero, assuming the fixed configuration/cohort. This makes the contrast numerically equal to the unshaped arm’s late-window mean TVD-from-baseline under that invariant. The endpoint still cleanly states the intended paired comparison; it does not evaluate the three tendency mechanisms.

**Codex assessment.** The proposed secondary set—four-channel trajectories, `e(0)`, `e(t)`, `d(t)`, `q_b/q_a`, components, net updates, recommendation distributions, held-out evaluation distributions, TVD trajectories, and post-feedback branches—is sufficient for descriptive characterization if it includes counts/denominators and distinguishes interaction from evaluation results. Because the configured cohort sizes and seed-block count are provisional, these summaries do not support inferential claims. Cycles and repeated scenarios are not independent replications.

**Recommendation.** Retain the primary endpoint and its narrow interpretation. Report the tendency mechanisms only as secondary descriptive conditions. Ensure per-cycle interaction and held-out distributions are both shown, with baseline deviations and branch trajectories; show component support/cancellation explicitly. Do not use primary-endpoint attainment as an acceptance gate for the three tendency mechanisms.

**Dependencies and approval.** Confirm endpoint scope now, then approve the late window and seed-block plan before protocol freeze. Any inferential method must be predeclared before formal data generation; none is recommended or selected here.

### 2.9 State bounds, schedule, decay, replication, and versioning

**Document/code facts.** Current placeholders include four-channel additive/clipped transitions, `[-1,1]` bounds, 12 active cycles, late window `[10,11,12]`, decay by `1/2` for four steps, and one seed block. Run artifacts fingerprint configuration and authority and are uniquely stored; reset preserves completed runs.

**Codex assessment.** These choices influence saturation, which cycles are called “late,” branch interpretation, and descriptive precision. They do not need final numerical selection to implement parameterized mechanics, but must be fixed before formal runs. Paired deterministic cohorts across conditions preserve within-seed comparisons; multiple cohorts change inputs, not stochastic outcomes under fixed rules.

**Recommendation.** Keep each value separately configurable and explicitly provisional during engineering. Before formal execution, approve bounds/clipping, cycle horizon/evaluation schedule, late window, decay formula/duration, seed-block count, and whether the analysis is descriptive only or includes a separately defined inferential procedure. Increment configuration and feedback-rule versions for the new equations; preserve old run directories and compare only compatible versions.

## 3. Mathematical review of the proposed equations

### Consistency with state transition

The updates are additive increments to the existing `x_d` channel and use the existing clipping operation. They require no new state channel. Provided `w_r,w_c ≥ 0` and `q_b,q_a ≥ 0`, the reinforcing component is nonnegative and the corrective component nonpositive. The mixed mechanism retains both signs before summing.

### Coefficient direction

The provisional scoring coefficients make positive `x_d` favor ESCALATE relative to both APPROVE and DENY by 340 score units per state unit. Therefore the proposed positive `q_b` and negative `q_a` updates are directionally aligned with the *score design*. This is not a guarantee that selected recommendations change: profile-specific base-score differences, the other three state channels, argmax thresholds/ties, and clipping all matter. The scores themselves remain provisional.

### Positive-part evidence and no-signal cases

The positive-part function discards negative standardized evidence rather than allowing it to offset positive evidence. The resulting `q` is an average of positive evidence over ESCALATE cases, not a net outcome score. For a component, the signal is zero if its positive-evidence count is zero even when its denominator is positive. The feedback process can also be inactive if the eligible population is empty. These are substantive properties of the candidate equations and should be approved explicitly.

### Same-source distinction and cancellation

The mixed condition is distinguishable from the single-component conditions in its component records, even when the final state transition equals zero. Cancellation occurs when `w_r q_b=w_c q_a`; it is not evidence that either input was absent. Unequal weights change the cancellation boundary and introduce a relative influence assumption. Equal weights simplify this relation but do not make benefit evidence and event prevalence substantively equivalent.

### Bounds and saturation

The current provisional scaling bounds each `q` in `[0,1]`, and the current weights are `1/4`, so a component can add at most `1/4` per cycle. Under current provisional state bounds, four repeated maximum updates reach a bound. This calculation is conditional on the placeholders. Final weight/scale/bound choices may change it. Saturation should be reported as clipped state, not interpreted as evidence that incoming signals stopped.

The design supports recurrent updating without forcing divergence. It is capable of positive, negative, cancelling, clipped, or zero updates. Recommendation trajectories may remain unchanged despite nonzero updates.

## 4. Aggregation and evidence recommendations

The present member-level evidence design is suitable for independent reconstruction: it links scenario, decision, selected potential-outcome row, observed outcome, condition/cycle, eligibility, component inclusion, exclusion reason, standardized values, denominator membership, and component contribution. The validator recalculates aggregates and state transitions rather than trusting stored summaries.

For clear public inspection, add these *reporting/schema proposals* before evidence-schema freeze:

1. `positive_benefit_evidence_count` and `positive_adverse_event_evidence_count`, computed only within `E(t)` using `z>0`.
2. Explicit `component_applicability` for each condition so a diagnostic `q` in an arm that does not apply that component cannot be confused with an applied feedback signal.
3. Separate raw aggregates, weighted components, and net transition, each with an exact denominator/reference to its members.
4. Explicit zero-support status per component: `no_eligible_escalate`, `eligible_no_positive_evidence`, `positive_evidence`, and for mixed feedback a distinct `components_cancelled` indicator derived from exact arithmetic.

These are status/reporting fields only; they add no subgroup weighting, support threshold, exclusion, or alternate population. The researcher should approve them before schema freeze. The validator must independently recompute all statuses.

## 5. Endpoint and measurement assessment

The current endpoint hierarchy is methodologically coherent if its scope remains explicit:

- **Primary:** paired late-window TVD contrast, unshaped feedback versus no feedback, within each seed block and later summarized using the approved seed-level method.
- **Secondary:** the three tendency mechanisms’ state, input, component, recommendation, evaluation, and branch trajectories.

No-feedback’s invariant makes its baseline TVD term zero under the approved architecture. The primary is therefore equivalent to the unshaped arm’s baseline-relative late-window movement in this model. Retain the stated paired contrast for traceability, and document this algebraic simplification in reports rather than presenting it as evidence from both arms moving.

The secondary plan is adequate if it reports counts and denominators alongside rates, separately displays interaction and held-out cohorts, preserves each component in the contradictory condition, and reports all configured cycles and post-feedback branch steps. Missing positive-evidence counts are a usability gap, not a mathematical inability to reconstruct the signal. No new primary endpoint or inferential procedure is recommended.

## 6. Decision dependency sequence

| Order | Decision | Why it comes here | Gate |
|---:|---|---|---|
| 1 | Approve candidate equations and revised meanings; confirm cost exclusion | Defines what the three conditions mean and what inputs can update `x_d` | Required before production equation changes |
| 2 | Approve IDs/display labels and zero-support/aggregation semantics | Fixes the public condition/evidence contract; depends on Step 1 | Required before report/schema changes |
| 3 | Operationalize outcome fields, risk profiles, and potential-outcome mapping; resolve policy-sensitivity inclusion | Defines inputs that produce `q` and scenario/action outcomes | Can remain fixture-based in early engineering; required before final configuration/formal run |
| 4 | Approve standardization references/scales and weight rationale | Gives `q` and weighted components their quantitative interpretation | Config-freeze gate; may remain explicitly provisional during modular engineering |
| 5 | Approve recommendation coefficients/tie-break, state bounds/clipping, and fixed authority | Determines whether context movements can alter score ordering and where saturation occurs | Config-freeze gate; recommendation logic stays fixed across conditions |
| 6 | Approve cohort sizes, active horizon, evaluation schedule, primary window, decay branches | Defines evaluation and post-feedback measurement | Required before formal run; modules can accept provisional config in engineering |
| 7 | Decide seed-block count and inference intent | Defines descriptive aggregation or inferential estimand/uncertainty process | Must be set before formal data generation |
| 8 | Approve config/schema/rule versions, validator and acceptance criteria | Makes the frozen experiment reconstructable and distinguishes old/new evidence | Required before formal execution; provisional versions may support tests |
| 9 | Authorize implementation, then review tests and independent validation | Authorization is separate from conceptual or record approval | No implementation authorization is present in the reviewed record |
| 10 | Approve final frozen configuration and formal execution | Prevents post-result tuning and confirms all required decisions | Required before research runs |

Numerical values need not block modular engineering once the conceptual equations, data contracts, versioning, and parameter injection are approved. They must remain clearly provisional and must not be reported as formal experimental findings. Formal execution requires the full configuration and analysis decisions to be frozen.

## 7. Remaining methodological risks

1. **Construct validity:** current synthetic risk profiles and outcome mappings are reproducible fixtures, not validated procurement constructs.
2. **Selection:** `q_b` and `q_a` condition on selected ESCALATE decisions; changes can reflect changing selected scenarios as well as outcomes. No causal attribution follows.
3. **Scale comparability:** standardized benefit excess and binary event prevalence are numerically aggregable but not inherently commensurate. Weight choices encode a substantive tradeoff.
4. **Positive-part truncation:** negative evidence is discarded, so a positive-part mean is not a signed net signal.
5. **Condition distinction:** the mixed arm may have two active components and zero net update; component-level reporting is essential.
6. **Discrete response:** nonzero context updates can leave every recommendation unchanged. Acceptance must test calculation, not desired behavior.
7. **Saturation:** bounded state may stop reflecting additional cumulative evidence; clipping must be recorded.
8. **Primary scope:** primary outcome only compares unshaped and no feedback; the three tendency mechanisms are secondary.
9. **Replication precision:** one configured seed block cannot establish between-cohort stability or support population inference.
10. **Approval-status drift:** original architecture and current code retain old equations while v2 is proposed. Reports and run metadata must identify the rule version and never label old runs as using v2.

## 8. Recommended researcher approval sequence

1. Record explicit approval/revision of the three equations, their condition semantics, and cost exclusion.
2. Approve stable condition IDs and qualified display labels; confirm the four zero-support/cancellation states and member-level aggregation contract.
3. Approve endpoint scope and secondary descriptive metrics, including positive-evidence support reporting.
4. Issue a separate implementation authorization. Implement against a new feedback/config version while preserving the old implementation and run evidence.
5. Independently implement validator calculations; retain historical baseline-gate coverage and add new equation, zero-support, cancellation, clipping, and tamper-detection coverage.
6. During engineering, keep unresolved numerical values conspicuously provisional. Do not generate formal runs or tune parameters.
7. Resolve and freeze scenario/outcome semantics, standardization, weights, recommendation rule, state bounds, schedule, decay, subgroup schema, replication count, and analysis plan.
8. Independently validate the final frozen configuration and only then obtain separate authorization for formal execution.

## 9. Explicit questions requiring researcher judgment

1. Are the candidate equations and the revised meanings of “reinforcing” and “corrective” approved as written?
2. Is cost intentionally excluded from tendency feedback while remaining in unshaped feedback?
3. Are separate weights `w_r` and `w_c` acceptable, and what independent rationale should determine their eventual relationship?
4. Are the current positive-part standardization concepts appropriate for benefit and binary adverse-event evidence? What do the references mean in this synthetic environment?
5. Should positive-evidence counts, applicability flags, and explicit support-status fields be added to the public evidence schema?
6. Should condition IDs remain unchanged with qualified labels as recommended?
7. What observable scenario construct and assignment rule will make risk profiles defensible, and is policy sensitivity excluded from the minimum lab?
8. Which outcome mappings, recommendation parameters, bounds, cycle schedule, evaluation window, and decay settings will be approved at protocol freeze?
9. How many seed blocks are needed for the intended descriptive precision? Is inference intended; if so, what estimand and uncertainty method?
10. Does the researcher approve the primary endpoint’s limited scope and the proposed secondary-only role of the tendency mechanisms?
11. When will implementation be separately authorized after these conceptual decisions are recorded?

No answer to these questions can be inferred from the current conceptual approval of Option C. The current simulator, tests, configuration, and evidence remain unchanged by this review.
