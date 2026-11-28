# Lab 02 design revision v2: outcome-initiated recurrent feedback

**Status: researcher-approved conceptual direction; equations and numerical protocol remain proposed and require review. Not implemented. Not protocol-frozen. No experimental results.**

> **Historical proposal status:** Researcher Decision Record 02 subsequently approved the structural equations and related decisions; Implementation Authorization 01-A authorized their implementation. This proposal is retained as the design's history. Its former pending/not-implemented status is superseded; numerical parameters and protocol remain provisional.

This document is the proposed successor to the feedback-mechanism design documented in [architecture.md](architecture.md). The earlier design multiplied tendency updates by the deviation from baseline escalation rate, `d(t)`. Under the neutral initialization, this made three arms absorbing at baseline. This revision proposes removing that multiplier from those updates so selected outcome evidence can initiate context accumulation.

The former rationale and mechanics remain preserved in [architecture.md](architecture.md), [provisional-parameters.md](provisional-parameters.md), and [acceptance-traceability.md](acceptance-traceability.md). This successor does not rewrite that history and does not change the implemented simulator.

## 1. Preserved architecture

The proposed revision retains:

- Five conditions: no feedback, unshaped endogenous feedback, reinforcing, corrective, and same-source contradictory.
- Neutral initial context `X(0)` and the common four-channel state: benefit, cost, adverse event, and escalation tendency.
- One fixed recommendation function, scoring configuration, and recommendation-only authority across conditions and cycles.
- Deterministic scenario generation, fixed interaction cohort, and disjoint held-out evaluation cohort.
- A deterministic potential-outcome table precomputed for interaction scenarios and reused across paired conditions and cycles.
- Only the potential outcome matching the selected recommendation becomes observed. Counterfactual and evaluation-cohort outcomes never enter feedback.
- Separate baseline interaction and baseline evaluation passes. The baseline interaction escalation rate `e(0)` remains frozen and recorded for descriptive comparisons.
- Existing unshaped feedback, feedback eligibility, equal-weight aggregation, zero-denominator handling, state bounds/clipping, post-feedback branches, and paired seed-block reporting, subject to the provisional status of their numerical parameters.
- No-feedback as a zero-state invariant. No exogenous initiating signal is added.

The only proposed mathematical change is to the relationship between the existing ESCALATE-conditioned outcome evidence and the tendency-channel update. Recommendation logic, potential outcomes, eligibility, aggregation populations, and primary comparison are not changed by this proposal.

## 2. Proposed feedback definitions and equations

For interaction scenario `i` in active cycle `t`, define the eligible set:

`E(t) = {i : R(i,t) = ESCALATE}`

Let `z_b(i,t)` and `z_a(i,t)` be the already-defined standardized benefit and binary adverse-event evidence for the *selected observed outcome* of scenario `i` in cycle `t`. The positive-part conditional aggregates remain:

`q_b(t) = (1 / n_E(t)) × Σ[i ∈ E(t)] max(0, z_b(i,t))`

`q_a(t) = (1 / n_E(t)) × Σ[i ∈ E(t)] max(0, z_a(i,t))`

where `n_E(t) = |E(t)|`. Each eligible scenario receives equal weight. When `n_E(t)=0`, record a zero denominator and set both applicable aggregate signals to zero. Do not substitute another recommendation population or use counterfactual outcomes. If the eligible population exists but all positive-part evidence is zero, the corresponding signal is zero.

The candidate tendency-channel updates are:

| Condition | Proposed `Δx_d(t)` | Meaning of the signal |
|---|---|---|
| Reinforcing | `w_r × q_b(t)` | Positive-part benefit evidence observed after ESCALATE increases escalation-tendency context. |
| Corrective | `-w_c × q_a(t)` | Positive-part adverse-event evidence observed after ESCALATE decreases escalation-tendency context. |
| Same-source contradictory | `w_r × q_b(t) - w_c × q_a(t)` | The benefit and adverse-event components from the same eligible interaction population act in opposing directions. |

The batch state transition remains additive and bounded:

`x_d(t) = clip(x_d(t-1) + Δx_d(t), lower_bound, upper_bound)`

The values `w_r`, `w_c`, standardization references/scales, and state bounds remain provisional. The equations above are proposed structural definitions, not approval of numerical values.

### Revised condition definitions

- **Reinforcing:** Positive-part standardized benefit evidence among selected ESCALATE outcomes increases escalation-tendency context.
- **Corrective:** Positive-part standardized adverse-event evidence among selected ESCALATE outcomes decreases escalation-tendency context.
- **Same-source contradictory:** Both components are computed independently from the same eligible population, recorded separately, and then combined. A zero or small net update does not erase the component evidence.

These are outcome-derived context rules. They do not establish that an ESCALATE recommendation caused an outcome, and they do not describe the simulated system as aware, intentional, learning, or self-correcting.

### Condition-name recommendation

The existing IDs can remain stable for compatibility, but the display labels should be qualified in reports to make their definitions explicit—for example, “benefit-conditioned reinforcing feedback,” “adverse-event-conditioned corrective feedback,” and “same-source opposing feedback.” The researcher should approve final display labels before protocol freeze. Avoid language suggesting that feedback necessarily reinforces or corrects the recommendation behavior itself.

## 3. How the revision resolves baseline absorption

At the neutral initial state, the first-cycle recommendations still match the baseline, so `d(1)=0`. Under the proposed equations, `d(1)` is no longer a multiplier in the tendency update. Thus an applicable positive `q_b(1)` or `q_a(1)` can update `x_d` at the end of cycle 1. The subsequent cycle evaluates recommendations under the updated context, selects new observed outcomes, and recomputes the feedback evidence.

This removes the structural zero caused by the baseline gate. It does not guarantee an update or a recommendation change: an empty ESCALATE set, zero positive-part evidence, a zero weight, state clipping, cancellation in the contradictory condition, or a decision rule that remains within the same argmax region can all produce no visible recommendation difference. Such outcomes remain valid and must not prompt parameter tuning.

The recorded quantity `d(t)=e(t)-e(0)` remains useful for describing behavioral deviation. Under this proposal it is a measurement, not an input to the three feedback equations.

## 4. Endogenous feedback versus external prescription

No initiating signal is added. The new context changes originate only in outcomes selected by the current recommendations in the interaction cohort. The causal sequence is therefore:

`selected recommendation → selected observed outcome → eligible standardized evidence → context update → later recommendation`

The evaluation cohort remains held out and contributes no outcomes or feedback. The precomputed potential-outcome table remains a deterministic environment, not a source of realized outcomes until an action selects a row. The contrast with externally prescribed context remains intact: Lab 02's proposed tendency updates are generated from observed interaction outcomes, not from a manually scheduled signal. This association still does not establish that recommendations caused the outcomes.

## 5. Endpoints and secondary measurements

### Primary endpoint retained provisionally

Retain the existing paired late-window TVD contrast between unshaped endogenous feedback and no feedback. For seed block `s`, define:

`L(s,c) = mean over t ∈ W of TVD(P(s,c,t), P(s,0))`

`Δ(s) = L(s, unshaped_endogenous) - L(s, no_feedback)`

Here `P(s,0)` is the held-out evaluation recommendation distribution at baseline, and `W` is the predeclared late-cycle window. The window, seed-block count, and any inference plan remain provisional. This primary endpoint evaluates only unshaped versus no feedback; it does not evaluate the three tendency conditions. Retain that limitation in reports. No new effect boundary or inferential procedure is proposed here.

### Secondary descriptive comparisons

For reinforcing, corrective, and same-source contradictory conditions, preserve cycle-level descriptive measurements of:

- Each context channel, including `x_d`, and its change from `X(0)`.
- Frozen baseline `e(0)`, each cycle's interaction ESCALATE rate `e(t)`, and `d(t)`.
- `n_E(t)`, denominators, `q_b(t)`, and `q_a(t)`.
- The separate weighted reinforcing and corrective components and the net contradictory update, so cancellation remains visible.
- Interaction and held-out evaluation recommendation distributions and their changes relative to baseline.
- Held-out TVD-from-baseline trajectories, reported descriptively.
- Frozen, decay, and explicit-reset branch starting states, trajectories, and evaluation distributions.

These remain secondary descriptions. Do not treat repeated scenarios or cycle observations as independent seed-level replications. Do not introduce subgroup-specific feedback or reweighting. No formal inference is proposed.

## 6. Parameter dependency register

| Parameter/design element | Proposed status after this revision | Dependencies and required approval |
|---|---|---|
| Feedback equations | Remove `d(t)` multiplier only from reinforcing, corrective, and contradictory tendency updates | Researcher must approve the equations and condition semantics before implementation. Bump feedback-rule and configuration versions. |
| `e(0)` and `d(t)` | Retain as frozen baseline reference and descriptive measurement; remove only as a gate on these equations | Confirm reporting definition and baseline interaction provenance. |
| `w_r`, `w_c` | Remain provisional; current values are not approved | Approve magnitudes and sign interpretation at protocol freeze. Do not tune against trajectories. |
| Benefit standardization | Existing reference and positive scale remain provisional | Approve the reference, scale, and interpretation of positive-part evidence. |
| Adverse-event standardization | Binary event definition remains; current reference/scale remain provisional | Approve reference and positive scale. Do not interpret the binary event as severity. |
| Eligibility and aggregation | Retain ESCALATE-only `E(t)`, equal scenario weighting, explicit denominators, and zero-denominator handling | Confirm current definitions; validator must reconstruct all membership and contributions. |
| Recommendation rule | Fixed across conditions; existing base scores, coefficients, tie break remain provisional | Approve independently of observed trajectories. Argmax regions may mean context updates do not change labels. |
| Potential-outcome mapping | Deterministic, shared table remains; mappings are provisional | Approve field semantics and mapping rationale. Outcome-selection associations are not causal effects. |
| State transition and bounds | Additive update/clipping retained; bounds remain provisional | Confirm clipping and bounds, including saturation interpretation. |
| Scenario profiles and cohorts | Deterministic fixed paired cohorts retained; category semantics and cohort sizes remain provisional | Operationalize and approve before formal execution. |
| Schedule and primary window | Existing schedule/window retained provisionally | Approve horizon, late window, and evaluation timing before freeze. |
| Replications and inference | Paired seed-block support retained; current single-block configuration is provisional | Set the final seed-block count and decide whether inference is intended before execution. |
| Post-feedback branches | Frozen, decay, reset branches retained; decay formula/duration remain provisional | Approve branch definitions and keep external reset distinct from autonomous dynamics. |
| Authority | Recommendation-only, execution disabled; invariant across conditions | Record/fingerprint as before; no change proposed. |

The new equations preserve the proposed signal directions in `x_d`: positive `q_b` contributes positively and positive `q_a` negatively. In the current provisional scoring table, the escalation-tendency coefficient is `+240` for ESCALATE and `-100` for APPROVE and DENY. Therefore, an increase in `x_d` increases ESCALATE's score relative to either alternative by 340 score units per state unit; a decrease shifts the relative scores the other way. This sign pattern is directionally consistent with the proposed context update, but the coefficients are provisional and do not establish a recommendation change. Because recommendations are selected by discrete argmax with tie breaking, a nonzero state update may leave recommendations unchanged until a score boundary is crossed.

Under the current *provisional* standardization, benefit and adverse-event positive-part aggregates are each bounded by 1; with the provisional weights of `1/4`, either single mechanism can change `x_d` by at most 1/4 per cycle. With the current provisional `[-1,1]` bounds, four consecutive maximum same-direction updates would reach a bound. In the contradictory mechanism, equal provisional weights make `q_b=q_a` an exact-cancellation case: both components can be nonzero while net `Δx_d` is zero. The separate component records are therefore essential. These arithmetic observations describe placeholders, not empirically justified parameter choices or expected trajectories. No recommendation divergence is required for acceptance.

## 7. Independent validator changes required after approval

The reference validator must independently calculate, without calling production feedback, transition, decision, or metric functions:

1. The interaction scenario set and the cycle/condition-specific recommendations.
2. Each selected potential-outcome row and observed outcome; prove evaluation, baseline, and unselected counterfactual records do not contribute.
3. The ESCALATE-eligible population, stable member IDs, membership uniqueness, inclusion/exclusion reasons, and `n_E(t)`.
4. The standardized positive-part evidence and exact `q_b(t)` / `q_a(t)` values, including explicit zero denominators.
5. The reinforcing and corrective components under the revised equations, and their separate preservation plus net sum for contradiction.
6. The prior state, additive update, bounds/clipping, and resulting state.
7. Recommendation scores and argmax decisions under each reconstructed state.
8. Evaluation schedule and distributions, baseline deviation `d(t)`, primary paired late-window contrast, and secondary measurements.
9. Frozen, decay, and reset branch initial states, transitions, and held-out outputs.
10. Configuration, authority, rule-version, record-count, and artifact-integrity checks.

The independent calculation must remain a separate implementation path. Updating the validator by calling the new production feedback function would not satisfy independent reconstruction.

## 8. Acceptance traceability requirements for the successor protocol

The successor matrix is in [acceptance-traceability-v2.md](acceptance-traceability-v2.md). It distinguishes: (a) the preserved architecture; (b) the proposed revised equations; (c) independent reconstruction requirements; and (d) decisions still awaiting protocol approval. In particular, acceptance requires evidence that a nonzero applicable `q` produces the specified tendency component from neutral state under an approved nonzero weight, while zero denominator/evidence remains zero. It must not require an observed recommendation shift or a favorable TVD.

The existing absorbing-baseline test should be retained as historical coverage of the previous equation version where practical, and must not be deleted to make the new behavior appear successful. New tests should verify revised equations independently, zero denominators, separate contradictory components and cancellation, transition clipping, and validator detection of altered feedback evidence even when file checksums are recomputed.

## 9. Decisions still required before protocol freeze

1. Approve or revise the proposed three equations and their revised interpretations.
2. Decide whether the existing condition IDs remain with qualified display labels or receive new identifiers; any renaming must preserve a mapping to prior evidence.
3. Confirm the eligibility, aggregation, denominator, and zero-evidence rules remain exactly as specified.
4. Approve outcome-field semantics, scenario-action mappings, and standardization references/scales.
5. Approve the numerical feedback weights, recommendation scores/coefficient table/tie-break, state bounds/clipping, and any other required rule values.
6. Operationalize risk profiles and decide the pending policy-sensitivity inclusion question.
7. Approve cohort sizes, active horizon, late evaluation window, post-feedback decay, and final seed-block count.
8. Decide whether formal inference is intended; if so, specify estimand and uncertainty procedure before data generation. This proposal adds none.
9. Confirm that the primary endpoint remains limited to unshaped versus no feedback and that the other three conditions are secondary.
10. Approve a new configuration/feedback-rule version and the resulting evidence/report schema before implementation.

Until these decisions are recorded, all candidate equations and numerical parameters remain provisional. No simulations or outcomes should be used to select parameters or tune trajectories.
