# Lab 02: Bounded Sensitivity Analysis Design Proposal 01

**Status: Draft for researcher decision. Not authorized for execution.**

Prepared 2026-11-28. This document proposes a compact numerical sensitivity design for the implemented Proposal 13 and RDR12 candidate system. No parameter range or design recommendation here is an approved researcher decision.

## 1. Purpose and scope

The proposed analysis asks whether descriptive interpretation of Lab 02 is materially dependent on a small, predeclared perturbation of active feedback weights within this deterministic synthetic system. It is not parameter optimization, calibration, hypothesis confirmation, real-world validation, or a search for preferred trajectories.

The recommendation is a local, discrete weight sensitivity screen around the approved nominal values. It holds the scenario/outcome environment, score function, state bounds, schedule, authority, conditions, and endpoint fixed. The nominal RDR12 configuration remains the reference. Outputs under perturbation are limitations or robustness descriptions; they do not select a replacement configuration.

No active-cycle simulation, sensitivity grid, research run, or evidence-generation activity was performed for this proposal. Calculations below are exact algebra, finite lookup aggregation, or score-boundary derivation from the implemented specification.

## 2. Authoritative sources and implementation status

Sources inspected include Researcher Decision Records 02–12; [Proposal 13](operational-scenario-outcome-mapping-proposal-13.md); [Numerical Parameter Decision Proposal 01](numerical-parameter-decision-proposal-01.md); [Parameter Sensitivity Analysis 01](parameter-sensitivity-analysis-01.md); current [architecture](architecture.md), [parameter register](provisional-parameters.md), [implementation status](implementation-status.md), and [acceptance traceability](acceptance-traceability.md); and `lab02/config.py`, `scenarios.py`, `outcomes.py`, `decision.py`, `feedback.py`, `simulation.py`, `validation.py`, and the Lab 02 engineering tests.

The runtime candidate configuration matches RDR12: weights `1/4`, bounds `[-1,+1]`, standardization 500/500 for benefit and cost and 0/1 for event, the approved score tables and DENY > ESCALATE > APPROVE tie order, `T=12`, `W={10,11,12}`, and four post-feedback half-decay steps. The implementation uses the balanced six-cell generator, fixed Proposal 13 lookup, fixed recommendation-only authority, and five approved conditions. The production simulator requires the exact RDR12 candidate configuration; the independent validator uses separate reference constants/calculations and currently rejects a changed configuration. No substantive design/implementation mismatch was found in these items.

Two nonfunctional history labels remain: the feedback module docstring still says “Provisional,” and `provisional_config()` remains as a backward-compatible name for the RDR12 candidate config. They do not alter runtime values. Sensitivity Analysis 01 also contains pre-implementation descriptions (generator v1/modular outcomes not yet implemented). Its approved-mapping equations and arithmetic remain useful; those historical status descriptions are superseded by the implementation-status and acceptance-traceability records. No substantive discrepancy is silently resolved here.

The fixed lookup's all-ESCALATE benefit values are zero. Standardized ESCALATE benefit is `z_b=(0-500)/500=-1`, so `max(0,z_b)=0`, `q_b(t)=0`, and `w_r q_b(t)=0` for every cycle and every `w_r`. Reinforcement is therefore not an active sensitivity dimension. The contradictory condition's reinforcing component is also zero; when adverse-event evidence is eligible, its tendency update is corrective only.

## 3. Preserved experiment

Any future authorized sensitivity execution must retain:

- All five conditions, the four state channels, and the fixed recommendation-only authority with execution disabled.
- The same 24-scenario interaction cohort and disjoint 12-scenario held-out cohort, assigned by the implemented six-cell rule; the same seed(s) and scenario IDs must be paired across parameterizations.
- All six Proposal 13 risk-profile/archetype cells and every fixed action-specific potential outcome.
- The approved action semantics, selected-outcome-only feedback, fixed scoring architecture, baseline and active-cycle sequence, and no-feedback invariant.
- `T=12`, `W={10,11,12}`, the primary endpoint, and the frozen, decay, and reset branches.
- The specified but structurally inactive reinforcing component.

A parameter perturbation changes one configured value for a sensitivity comparison; it does not add a condition. No new scenario, outcome, feature, mechanism, endpoint, inference procedure, or success threshold is proposed.

## 4. Quantitative analysis

### 4.1 Standardized outcomes and fixed-cohort signal envelopes

With the approved references/scales, `z_b=(benefit-500)/500`, `z_c=(cost-500)/500`, and `z_a=adverse_event`. Across the exact fixed lookup:

| Dimension | Lookup range | Standardized row range | Balanced-cohort equal-weight mean range over arbitrary action choices |
|---|---:|---:|---:|
| Benefit | 0–800 GU | `[-1, 3/5]` | `[-1, 33/100]` |
| Cost | 100–860 RU | `[-4/5, 18/25]` | `[-52/75, 7/15]` |
| Adverse event | `{0,1}` | `{0,1}` | `[1/6, 5/6]` |

The mean bounds use four scenarios per cell and, for each cell, the minimum or maximum available action value. They are exact action-selection envelopes for one cycle, not predictions of the policy's selected actions. The event lower bound is `1/6` because the PROFILE_C/RESOURCE_CONSTRAINED cell has an event under all three actions; the upper bound is `5/6` because PROFILE_A/OPPORTUNITY_RICH has no event under any action.

At nominal weights, one-cycle unshaped signal envelopes are:

| Channel | Per-cycle weighted envelope at `w=1/4` | 12-cycle sum before clipping |
|---|---:|---:|
| Benefit | `[-1/4, 33/400]` | `[-3, 99/100]` |
| Cost | `[-13/75, 7/60]` | `[-52/25, 7/5]` |
| Adverse event | `[1/24, 5/24]` | `[1/2, 5/2]` |

The cumulative values independently repeat each cycle's extreme; they are conservative envelopes and are not jointly reachable trajectories. Under the proposed weight bracket `[3/16,5/16]`, the corresponding union of one-cycle envelopes is benefit `[-5/16,33/320]`, cost `[-13/60,7/48]`, and event `[1/32,25/96]`. Repeating those extremes for 12 cycles gives broad unclipped envelopes `[-15/4,99/80]`, `[-13/5,7/4]`, and `[3/8,25/8]`, respectively. These can cross a state bound mathematically; whether the fixed scorer can produce the required repeated action mixtures is not established by these bounds.

Tendency feedback uses only current ESCALATE-selected observed outcomes. The selection-agnostic bound is `q_a∈[0,1]`, hence nominal corrective update `[-1/4,0]` and broad 12-cycle sum `[-3,0]`. Proposal 13 tightens the fixed-scorer trajectory analytically: only PROFILE_C is initially ESCALATE; its eight interaction cases contain four event-zero and four event-one ESCALATE outcomes. Therefore `q_a=1/2` while PROFILE_C remains eligible. A and B do not become ESCALATE as `x_d` decreases. Once C switches to DENY, the eligible count is zero and no substitute population is used. Thus nominal corrective tendency follows `0,-1/8,-1/4,-3/8` and then stops; it does not reach a bound. Reinforcing remains exactly zero.

### 4.2 Exact first-cycle transitions

At `X(0)`, all six cells select APPROVE for A, DENY for B, and ESCALATE for C. The baseline selected outcomes therefore yield standardized cohort means `z̄_b=-31/60`, `z̄_c=-1/3`, and event rate `1/3`; among the eight eligible C-profile ESCALATE cases, `q_a=1/2`. This is a symbolic one-cycle calculation from fixed inputs, not an executed cycle.

| Weight | Unshaped benefit transition | Unshaped cost transition | Unshaped event transition | Corrective `x_d` transition when eligible |
|---:|---:|---:|---:|---:|
| `3/16` | `-31/320` | `-1/16` | `1/16` | `-3/32` |
| `1/4` | `-31/240` | `-1/12` | `1/12` | `-1/8` |
| `5/16` | `-31/192` | `-5/48` | `5/48` | `-5/32` |

Under each first-cycle unshaped update, no baseline winner changes: the smallest relevant A-vs-D or D-vs-E margin remains positive in the affected profile after substituting the exact state. This does not establish that later cycles preserve those recommendations; later action selection feeds back into subsequent signals.

### 4.3 Score margins, boundaries, and endpoint relevance

The zero-state score margins (APPROVE−DENY, DENY−ESCALATE, APPROVE−ESCALATE) are A `(100,100,200)`, B `(-100,100,0)`, and C `(-100,-100,-200)`. Subtracting the approved scores gives:

```text
APPROVE−DENY = m_AD + 240x_b − 240x_c − 120x_a
DENY−ESCALATE = m_DE + 120x_b − 240x_a − 340x_d
APPROVE−ESCALATE = m_AE + 360x_b − 240x_c − 360x_a − 340x_d
```

The full mathematical state box permits absolute context shifts up to 600, 700, and 1300 score points for these margins. Those capacities exceed some baseline margins but do not show that any corner or ranking is reachable. `x_d` does not affect APPROVE−DENY. Its PROFILE_C DENY/ESCALATE boundary is `-100-340x_d=0`, or `x_d=-5/17`; DENY wins the exact tie under the approved priority.

Coefficient perturbation could change a decision near a reachable boundary: at `x_d=-5/16`, the nominal PROFILE_C DENY−ESCALATE margin is `-100+340(5/16)=25/4` score points. Reducing ESCALATE's `x_d` coefficient from 240 to 220 changes the relative tendency coefficient from 340 to 320 and makes that margin exactly zero; DENY then wins the tie. This is an illustration of sensitivity in the fixed model, not a proposed coefficient change. Such a perturbation would alter the recommendation function itself, and no coefficient tolerance has been researcher-approved.

For proposed corrective weights `3/16`, `1/4`, and `5/16`, each eligible cycle updates `x_d` by `-3/32`, `-1/8`, or `-5/32`. The first held-out evaluation state reaches/crosses the C boundary after 4, 3, or 2 feedback transitions, respectively; the next interaction pass uses that state and consequently has no eligible ESCALATE cases. The terminal state is `-3/8` for the first two settings and `-5/16` for `5/16`. These are exact fixed-cohort consequences of the specified scorer, tie rule, and lookup, not simulated records. They affect secondary corrective/contradictory trajectories, not the primary contrast, whose arms are only unshaped and no-feedback.

Only the three unshaped weights can directly affect the defined primary endpoint `Δ(s)`: they update the unshaped state used in held-out evaluation, and the score rule can convert later state changes into discrete recommendation changes. `w_c` affects the corrective and contradictory secondary conditions only. `w_r` has no effect anywhere under this lookup. Decay affects post-feedback branch outputs only. Bounds could affect the active primary path only if unshaped state reaches clipping; the broad envelopes do not establish this. No inference about robustness can be made until authorized execution produces validated records.

## 5. Candidate dimension assessment

| Candidate dimension | Assessment | Recommendation |
|---|---|---|
| Unshaped benefit, cost, and adverse-event weights | Directly scale separate state channels. Their later effects interact through common argmax scoring, selected outcomes, and clipping. Can influence the primary endpoint. | Include in a small one-at-a-time screen, with two limited joint unshaped-weight checks to expose co-movement. |
| Corrective tendency weight `w_c` | Directly scales secondary `x_d` changes. Fixed-cohort behavior has a known score threshold and discrete overshoot; no state clipping at proposed values. | Include one-at-a-time; report onset cycle and secondary condition distributions. |
| Reinforcing `w_r` | `q_b=0` structurally, so all positive or zero values produce the same zero update. | Exclude from active sensitivity. Record as structural inactivity; do not perturb to activate it. |
| Common state bounds `[-1,+1]` | Corrective `x_d` is analytically far from bounds. Unshaped broad envelopes cross them, but scorer-reachable clipping has not been established. Changing bounds changes the clipping domain and may affect several channels together. | Hold fixed. Record raw proposed transitions/clipping in any future authorized execution. If nominal clipping is observed and materially truncates state, request a separate researcher decision before bound perturbation. |
| Score coefficients | Margins can be crossed at reachable tendency states; modest coefficient changes near a margin could change discrete choices. But changing coefficients changes the fixed recommendation model itself and no defensible tolerance interval is approved. | Exclude. Keep coefficients, base rows, and tie order fixed; a score-model robustness study requires a separate decision. |
| Horizon and primary window | Changing `T` or `W` changes the observation schedule and/or the estimand, not merely a numerical input to the same estimand. | Exclude; retain `T=12`, `W={10,11,12}`. Treat any alternative as a design amendment and researcher decision. |
| Post-feedback decay factor/duration | Affects frozen/decay/reset secondary branch comparisons, not the active-cycle primary endpoint. It is an externally imposed geometric contraction, not a recovery process. | Exclude; retain `1/2` and four transitions as a fixed descriptive branch. |
| Potential-outcome mapping and standardization | Mapping changes define a different synthetic environment; scales/reference are already approved by RDR10 and interact with weights through the standardized signals. | Hold all six mappings and RDR10 scales/references fixed. Mapping or standardization changes require separate researcher authorization. |

## 6. Proposed bounded design for researcher consideration

### Included parameter values

For each of the four active weights, propose the same small discrete bracket:

```text
lower = 3/16; nominal = 1/4; upper = 5/16
```

This is an analyst-proposed local ±25% arithmetic perturbation around the approved nominal value. The endpoints remain positive, preserve the sign and eligibility of each active mechanism, and bound a single weight's direct magnitude change to one quarter of nominal. The bracket is not empirically calibrated and is not asserted to be a “reasonable operating range.” It is recommended instead of promoting Sensitivity Analysis 01's factor-of-two diagnostic probes to formal bounds. Researcher approval is required before use.

Proposed discrete configuration set:

1. One nominal reference: all four active weights `1/4`.
2. Eight one-at-a-time configurations: set exactly one of unshaped benefit, cost, unshaped adverse event, or corrective tendency to `3/16` or `5/16`; keep all other values nominal.
3. Two limited interaction configurations: set all three unshaped weights together to `3/16`, then together to `5/16`; keep `w_c=1/4`. These check whether co-movement among the three state channels behaves differently from separate changes under the shared scorer. No exhaustive combinations are proposed.

This is 11 configurations including the nominal reference. Every configuration replays the same five conditions; perturbations are configuration-level comparisons, not added experimental conditions. Use the same predeclared seed and cohort IDs for every configuration. The current candidate config specifies one seed block; this proposal recommends one researcher-selected seed for this bounded screen and makes no across-seed or inferential claim. The exact seed must be fixed before any authorized execution. Any expansion to more seed blocks requires a separate pre-execution decision.

### Fixed and excluded values

Hold `w_r=1/4` in the recorded configuration but do not include it as an active factor; the resulting update remains zero. Hold state bounds, RDR10 standardization, all base scores and coefficients, tie order, six-cell assignment, lookup, cohort sizes, authority, `T`, `W`, decay, and all condition definitions fixed. Do not execute factor-of-two probes, change mappings, tune any setting, or run optimization.

## 7. Outputs and interpretation

For every validated configuration and paired seed, report:

- The unchanged primary endpoint `Y(s,c)=mean_{t∈{10,11,12}} TVD(P(s,c,t),P(s,c,0))` and `Δ(s)=Y(s,unshaped)-Y(s,no_feedback)`, plus the signed difference from the nominal `Δ`.
- Cycle-specific recommendation counts/rates and TVD-from-baseline for each condition; report counts and denominators by risk profile and case archetype. Keep subgroup descriptions secondary and do not infer from individual scenarios as independent samples.
- Each context-channel path, raw additive update before clipping, clipped state, and any clipping cycle/channel. Report zero clipping as a result when applicable.
- For each cycle and condition, eligible ESCALATE count, positive-evidence support, denominators, `q_b/q_a`, component values/applicability, net tendency change, and zero-support status. Preserve `q_b=0` and the separate corrective contribution.
- First cycle with any recommendation-distribution change from baseline and its exact cells/counts; descriptive branch metrics after frozen, decay, and reset, clearly separate from active outcomes and the primary endpoint.
- For each nonnominal configuration, exact absolute and signed changes from nominal. If more than one seed is later authorized, show seed-level responses and ranges with equal seed weighting; do not pool scenarios or assert statistical significance.

No universal materiality threshold is justified by the approved design. Do not add pass/fail labels. Report exact TVD, rate-point changes, state differences, clipping, direction, and timing. A result that changes under perturbation is a parameter-dependence limitation to preserve, not a reason to change the model. Null, unfavorable, or unexpected results are retained. No causal interpretation is made from ESCALATE-conditional aggregates. Decay/reset remain externally imposed interventions.

## 8. Future reproducibility and independent validation requirements

If this proposal is approved and later execution separately authorized, preserve for every configuration:

- The complete nominal config and exact perturbation ID/value/rationale; all unchanged fields; config and protocol fingerprints; and distinct parameterization/version identifiers.
- Seed(s), exact interaction/evaluation membership and order, generator/outcome/decision/feedback/simulator/validator versions, and the fixed lookup fingerprint.
- Per-condition records, feedback support and denominators, raw/clipped state transitions, evaluations, primary/secondary outputs, branch outputs, and clipping/support anomalies.
- Independent validation output; expected record counts; per-file SHA-256 checksums; failed-run/deviation records; and enough inputs to reconstruct all results. Preserve completed runs when resetting transient state.

The current validator intentionally requires the exact nominal config. A future sensitivity validator must not weaken that rule by trusting arbitrary config values. Instead, it should independently contain the approved nominal reference and an explicit allowlist of the researcher-approved perturbation IDs and exact values. It should verify that a run differs from nominal only in the declared weight field(s), confirm identical authority, cohorts, mappings, score settings, schedule, and branches, and independently recompute all outputs using reference calculations rather than production simulator functions. Unknown perturbations or undeclared config changes must invalidate the run. Manifest checksums detect file inconsistency/modification; they do not establish authorship or cryptographic immutability.

## 9. Limitations and unresolved choices

- The proposed ±25% bracket is a bounded analyst choice without empirical calibration. It is not a claim about plausible real-world values and requires researcher approval.
- OAT results do not capture all interactions. The two grouped unshaped-weight corners provide a limited check, not a factorial interaction model.
- A single paired seed describes only that deterministic cohort. Generalization across cohorts is not established; additional seed blocks need a separate decision.
- Broad signal/cumulative envelopes are not fixed-scorer reachable trajectories. Tendency boundary calculations are exact for the fixed cohort and scorer; unshaped clipping reachability remains unverified without authorized execution.
- The six-cell lookup repeats outcome types and is not probabilistic or empirically calibrated. Risk profile's dual role prevents isolating its score and outcome pathways.
- Reinforcing is structurally inactive. This sensitivity design cannot compare active reinforcement against correction.
- A score-coefficient or state-bound sensitivity may be warranted only if a separately authorized result shows that the fixed candidate design's interpretation materially depends on those choices; this proposal does not authorize such a follow-up.

## 10. Researcher decisions requested

Please decide explicitly whether to:

1. Approve, revise, or reject the four-weight local bracket `{3/16, 1/4, 5/16}` and the 11-configuration design (nominal, eight one-at-a-time settings, and two unshaped joint checks).
2. Retain one paired seed block or specify a different seed list/count before execution; the proposed screen makes no cross-seed or inferential claim.
3. Approve the listed output set and the rule to report magnitudes/directions without a universal materiality threshold.
4. Keep state bounds, scores, schedule, decay, standardization, mappings, and `w_r` excluded as recommended, or identify any separate design review needed.

Approval of this design would not itself authorize execution; implementation changes to support perturbation configurations, protocol freeze, and formal research execution each remain subject to their applicable separate authorization.

## 11. Authorization statement

This proposal is a recommendation for researcher decision only. No bounded sensitivity analysis, sensitivity simulation, formal research run, or research evidence generation has been executed. No approved default or outcome mapping has been changed. No implementation, test, configuration, Proposal 13, or researcher decision record has been modified for this task. Protocol freeze and formal execution are not authorized.
