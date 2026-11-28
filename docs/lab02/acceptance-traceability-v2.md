# Lab 02: Acceptance Traceability v2
## Outcome-Initiated Recurrent Feedback

> **Historical design contract.** This document records the earlier v2 structural implementation authorization and its status at that time. Proposal 13 and Researcher Decision Records 10–12 later approved the operational mapping and numerical candidate settings, and implementation was separately authorized. Current acceptance and status are recorded in [Implementation Acceptance Traceability](acceptance-traceability.md) and [implementation status](implementation-status.md). Where this historical document describes reinforcing input as behaviorally active or mapping/parameters as unresolved, later researcher decisions control. Historical test counts and statuses below are not current results.

This version updated the v2 proposal using [Researcher Decision Record 02](researcher-decision-record-02.md). “Implemented and tested” in its historical tables referred to engineering acceptance with the earlier test fixtures; it did not mean parameters or protocol were frozen and did not claim a formal experimental result. The current implementation uses the RDR11-preserved structurally inactive reinforcing mechanism under Proposal 13.

## 1. Status and acceptance conventions

The current simulator and validator implement the approved v2 outcome-initiated equations. The historical baseline-gated behavior remains recorded as v1 history and regression coverage; it does not satisfy the v2 criteria by itself. The full Lab 02 suite currently passes 28 tests, including AT2-T01 through AT2-T18, independent reconstruction, exact-cancellation and zero-eligibility validator fixtures, temporary-run validation, and tamper-detection tests.

Status labels in the traceability tables mean:

- **Existing v1 behavior; revise for v2:** implemented behavior is present, but it conflicts with the approved v2 requirement or only serves as historical coverage.
- **New requirement:** was not part of the earlier implementation and must be added for v2; its current status is stated in the matrix.
- **Deferred protocol decision:** a researcher decision or frozen configuration is still required at the named stage.
- **Documentation requirement:** must be represented accurately in configuration, evidence, reports, or user-facing documentation when those are authorized.

This document identifies minimum semantic acceptance requirements. It does not freeze final field names, file layout, or a complete evidence schema. Those remain subject to configuration and evidence-schema finalization before formal execution.

## 2. Approved design contract

### 2.1 Outcome-initiated tendency updates

For cycle `t`, eligible scenarios are `E(t) = {i : R(i,t) = ESCALATE}` and `n_E(t) = |E(t)|`. For each eligible scenario, `z_b(i,t)` is the standardized benefit evidence and `z_a(i,t)` is the standardized binary adverse-event evidence from its selected observed outcome. The approved equal-weighted positive-part aggregates are:

`q_b(t) = (1 / n_E(t)) × Σ[i ∈ E(t)] max(0, z_b(i,t))`

`q_a(t) = (1 / n_E(t)) × Σ[i ∈ E(t)] max(0, z_a(i,t))`

When `n_E(t)=0`, applicable signals are explicitly zero and no alternate denominator or population is used. The approved structural tendency updates are:

| Condition | Approved tendency update |
|---|---|
| `reinforcing` | `Δx_d(t) = w_r × q_b(t)` |
| `corrective` | `Δx_d(t) = -w_c × q_a(t)` |
| `same_source_contradictory` | `Δx_d(t) = w_r × q_b(t) - w_c × q_a(t)` |

For the contradictory condition, preserve benefit and adverse-event components separately before combining them. The state transition is bounded and additive: `x_d(t) = clip(x_d(t-1) + Δx_d(t), lower_bound, upper_bound)`. The baseline deviation `d(t)=e(t)-e(0)` remains a descriptive measure and is not a multiplier or activation gate in these updates.

These equations permit a context-state transition from neutral initialization when applicable positive evidence and the corresponding approved weight are nonzero. They do not promise recommendation divergence, any minimum trajectory change, or a particular endpoint result. A fixed argmax recommendation can remain unchanged despite a state change.

### 2.2 Approved aggregation and cost boundary

Only eligible ESCALATE recommendations contribute to `q_b` and `q_a`; each eligible scenario receives equal weight. Benefit and adverse-event evidence are separately positive-part standardized. No reweighting, alternate population, post hoc exclusion, minimum-support threshold, or counterfactual/baseline/evaluation record may be introduced.

Cost remains part of the unshaped outcome-feedback mechanism. Cost is deliberately excluded from the reinforcing, corrective, and same-source contradictory tendency updates. This is a scoped design choice; it is not a claim that cost is unimportant or irrelevant to the research question.

### 2.3 Identity, labels, and endpoints

Keep the existing machine-readable condition IDs in stored artifacts and validation output: `reinforcing`, `corrective`, and `same_source_contradictory`. Human-readable labels are:

| ID | Approved display label |
|---|---|
| `reinforcing` | Benefit-evidence tendency increase |
| `corrective` | Adverse-event-evidence tendency decrease |
| `same_source_contradictory` | Opposing same-source evidence updates |

Labels describe the rule, not a guaranteed behavioral effect. Do not describe these mechanisms as learning, awareness, intent, self-correction, or guaranteed behavioral reinforcement/correction.

The sole primary endpoint remains the paired late-window TVD contrast between `unshaped_endogenous` and `no_feedback`:

`L(s,c) = mean[t ∈ W] TVD(P(s,c,t), P(s,0))`

`Δ(s) = L(s, unshaped_endogenous) - L(s, no_feedback)`

The no-feedback state and held-out evaluation distribution remain invariant across cycles, so `L(s, no_feedback)=0` and this contrast is algebraically equal to the unshaped arm's mean late-window TVD-from-baseline. Preserve and report the paired estimand as defined; explain this invariant and its implication rather than presenting the algebraic simplification as a second endpoint. Reinforcing, corrective, and contradictory outcomes are secondary mechanism measurements, not additional primary endpoints.

## 3. Acceptance traceability matrix

All rows below state acceptance requirements. The current status column distinguishes implementation and test evidence from historical behavior or deferred decisions. Production acceptance requires the production criterion, the independent validator criterion, and the associated regression tests to pass. A test against the former equations alone does not establish v2 acceptance.

| ID | Researcher decision reference | Design reference | Production implementation requirement | Independent validator requirement | Regression-test requirement | Current status | Dependency / gate |
|---|---|---|---|---|---|---|---|
| AT2-01 | Decision Record 02 §§2–3 | Design Revision v2 §§2–3 | Implement `w_r q_b` for reinforcing, `-w_c q_a` for corrective, and separate benefit/adverse components for contradictory; omit `d(t)` from all three updates. Keep `e(0)` and `d(t)` as measurements. | Independently reconstruct selected outcomes, `q_b`, `q_a`, each weighted component, net update, prior state, clipping, and resulting state without calling production feedback or transition code. | Positive-evidence-from-neutral tests for reinforcing and corrective; contradictory formula/component test. Preserve the v1 absorbing-equation test as historical coverage, labeled by rule version. | **Implemented; regression and independent reconstruction tests pass.** | Structural decision approved; numerical weights/scales and bounds remain provisional. |
| AT2-02 | Decision Record 02 §§2–3 | Design Revision v2 §§2–3 | With an applicable positive signal and nonzero configured weight, allow the corresponding context state to move from neutral, subject to clipping. Do not add a requirement that recommendations diverge. | Independently verify activation from neutral when the stated inputs are present and distinguish it from recommendation output. | Neutral-state activation tests with controlled positive evidence and nonzero weight; assert formula/state, not recommendation divergence. | **Implemented; regression and independent reconstruction tests pass.** | Numerical values remain provisional until configuration freeze. |
| AT2-03 | Decision Record 02 §5 | Design Revision v2; this contract §2.2 | Form the eligible set only from interaction-cohort, current-cycle ESCALATE recommendations linked to selected observed outcomes. Record exact eligible identities and denominator. | Rebuild eligible membership, uniqueness, exclusion reasons, and denominator from decision/outcome records; reject non-ESCALATE, baseline, evaluation, counterfactual, or unselected records. | No-eligible-ESCALATE test; non-ESCALATE exclusion test; verify exact denominator and stable membership links. | **Implemented; regression and independent reconstruction tests pass.** | Final evidence schema must retain reconstructible member provenance. |
| AT2-04 | Decision Record 02 §§3, 5 | Design Revision v2; this contract §2.1 | Give each eligible scenario equal weight in the positive-part `q_b` and `q_a` aggregates. Keep benefit and adverse evidence separate; no reweighting, substitution, exclusion, or minimum-support threshold. | Independently calculate both sums and denominators from individual eligible evidence, then compare aggregate values and membership. | Equal-weight test with deliberately unequal scenario values; exclusion test proving non-ESCALATE cases do not affect aggregates. | **Implemented; regression and independent reconstruction tests pass.** | Standardization and binary adverse-event interpretation remain provisional. |
| AT2-05 | Decision Record 02 §5 | Design Revision v2; this contract §2.2 | Distinguish `n_E=0` from `n_E>0` with zero positive benefit support and from `n_E>0` with zero positive adverse-event support. Record counts and zero signals without substituting a population. | Independently reproduce denominator, positive-support counts, and the distinct zero-support status for each component. | Tests for (a) zero eligible cases, (b) eligible cases with zero positive benefit evidence, and (c) eligible cases with zero positive adverse-event evidence. | **Implemented; regression and independent reconstruction tests pass.** | No minimum-support threshold or alternate population is authorized. |
| AT2-06 | Decision Record 02 §§3, 5 | Design Revision v2; this contract §2.1 | Record each component's applicability, positive evidence support count, weighted component value, nonzero status, and the contradictory net update. Keep the contradictory benefit and adverse components visible before combination. | Independently calculate component applicability and values, then net update; verify both nonzero components remain present when they cancel or sum to zero. | Tests for both contradictory components active and exact net cancellation; test zero-net cases where components are absent/zero separately from cancellation. | **Implemented; regression and independent reconstruction tests pass.** | Final formal reporting schema may require an approved versioned refinement. |
| AT2-07 | Decision Record 02 §6 | Design Revision v2; this contract §2.2 | Keep cost in unshaped outcome feedback and exclude it from all three tendency updates. This exclusion is intentional and limited to the approved mechanisms. | Recalculate tendency updates from benefit/adverse evidence only; independently check cost remains in unshaped feedback records and signal. | Hold benefit/adverse inputs fixed while changing cost and assert tendency updates do not change; separately assert cost changes the unshaped feedback signal where the configured rule makes it applicable. | **Implemented; regression and independent reconstruction tests pass.** | Cost's role remains limited to the approved channel; no claim of overall irrelevance. |
| AT2-08 | Decision Record 02 §§3, 9 | Design Revision v2 §§3–4 | Apply the approved additive state transition and configured clipping bounds; expose prior state, raw component/net update, and resulting state sufficiently for reconstruction. | Independently apply the transition and clipping from prior state and verify boundary saturation. | State-bound and saturation tests, including values inside and beyond each bound. | **Implemented; regression and independent reconstruction tests pass.** | Bound values remain provisional. |
| AT2-09 | Decision Record 02 §4 | Design Revision v2; this contract §2.3 | Preserve condition IDs in configuration/evidence/validation artifacts and use only approved qualified labels for human-readable output. Do not add ID aliases or rename stored conditions. | Check stable IDs and exact ID-to-display-label mapping in artifacts and validation output; reject unapproved behavioral-effect claims in labels. | Assert IDs remain unchanged; assert approved display labels and serialized ID stability. | **Implemented; regression tests pass.** | Structural labels approved; reporting schema remains provisional. |
| AT2-10 | Decision Record 02 §§7, 9 | Design Revision v2 §5; this contract §2.3 | Report the paired late-window unshaped-minus-no-feedback TVD-from-baseline contrast as the sole primary endpoint. Keep no-feedback state and evaluation invariant. Explain that its baseline TVD is zero and the paired contrast therefore simplifies algebraically to unshaped mean TVD-from-baseline. | Independently rebuild paired cohort distributions, per-cycle TVD-from-baseline, the late-window arm means, and their contrast; verify no-feedback invariance. | No-feedback state/evaluation invariance test; primary endpoint scope and calculation test, including the zero no-feedback term. | **Implemented; regression and independent reconstruction tests pass.** | Late window and evaluation design remain provisional. |
| AT2-11 | Decision Record 02 §7 | Design Revision v2 §5; this contract §2.3 | Present reinforcing, corrective, and contradictory trajectories/components and other tendency measurements as secondary descriptive mechanism results. Do not label them primary or apply an unapproved inference procedure. | Reconstruct secondary measurements from underlying records and verify their labels/report hierarchy. | Test primary/secondary labeling and ensure secondary conditions do not enter the primary endpoint calculation. | **Implemented; regression tests pass.** | No inference plan is approved. |
| AT2-12 | Decision Record 02 §§1, 9 | Design Revision v2 §6 | Preserve prior runs and evidence under their original configuration/rule versions; write v2 artifacts as a new version and never reinterpret v1 results with v2 equations. | Verify rule/config version, artifact counts/checksums, and version-compatible comparisons; flag inconsistent or tampered artifacts. | Existing tampering tests may remain; add version mismatch and altered-artifact cases against the independent validator. | **v2 config/rule version and nondestructive unique run storage implemented; independent validation passes.** | Cross-version comparison is not supported; version-specific validation remains required. |
| AT2-13 | Decision Record 02 §§9–10 | Design Revision v2 §6 | Keep the production calculation path explicit and auditable; do not call validator reference calculations from production. | Implement separate reference calculations; do not call production feedback, aggregation, scoring, decision, transition, or metric functions. Reconstruct observed-outcome selection, condition signals, state, recommendations, branches, and metrics from artifacts. | Independent validator must reject a recomputed-checksum decision tamper and inconsistent component/state/metric artifacts; retain separate production-vs-reference tests. | **Implemented; independent reconstruction and recomputed-checksum tamper tests pass.** | Shared specification/configuration remains a conceptual common-mode limitation. |
| AT2-14 | Decision Record 02 §§1, 9 | Design Revision v2 §§1, 6 | Preserve the five conditions, paired interaction/evaluation cohorts, potential-outcome table, observed-outcome selection, recommendation function, authority, and post-feedback branches; only the approved tendency updates/reporting change absent separate approval. | Verify condition/cohort membership, disjoint interaction/evaluation IDs, shared potential outcomes, fixed recommendation configuration and authority, selected-outcome links, and branch provenance. | Add invariant checks showing v2 updates do not alter scenario inputs, cohort assignment, potential outcomes, recommendation logic, authority, or branch structure. | **Implemented; regression and independent reconstruction tests pass.** | Cohort/environment values remain provisional. |

## 4. Minimum support and validator evidence

For every condition-cycle, the evidence and independent validation must make it possible to recover at least:

- Eligible ESCALATE count, exact denominator, stable member identities, and inclusion/exclusion basis.
- Positive benefit-evidence and positive adverse-event-evidence support counts.
- Component applicability, raw aggregate values, weighted component values, and whether each weighted component is nonzero.
- For contradictory feedback, both component values before combination, net transition, and whether a zero net is due to all-zero/absent components or cancellation between nonzero components.
- Prior tendency state, unclipped update, clipped state, and rule/config version.

The validator must independently reconstruct these values from linked selected observed outcomes. It must not rely on production feedback, aggregation, scoring, recommendation, transition, or metric functions. Diagnostic q values for a condition where a component is not applied must be labeled diagnostic and marked not applicable; they must not be described as applied feedback. No required behavioral direction or nonzero recommendation divergence is an acceptance boundary.

## 5. Regression-test map

The following test scenarios are implemented and pass in the Lab 02 suite. They supplement rather than erase versioned v1 regression coverage.

| Test ID | Scenario | Acceptance requirement |
|---|---|---|
| AT2-T01 | Reinforcing with positive benefit evidence from neutral state | Positive configured benefit component moves the tendency state according to the approved formula, subject to clipping; no recommendation change required. |
| AT2-T02 | Corrective with positive adverse-event evidence from neutral state | Positive configured adverse component moves the tendency state in the approved corrective direction, subject to clipping. |
| AT2-T03 | No eligible ESCALATE recommendations | Denominator is zero; eligible set is empty; applicable component signals are zero; no substitute population is used. |
| AT2-T04 | Eligible ESCALATE cases but zero positive benefit evidence | Positive denominator and zero benefit support/signal are reported distinctly. |
| AT2-T05 | Eligible ESCALATE cases but zero positive adverse-event evidence | Positive denominator and zero adverse support/signal are reported distinctly. |
| AT2-T06 | Both contradictory components active | Separate benefit and adverse components are recorded and independently reconstructible before combination. |
| AT2-T07 | Contradictory components cancel exactly | Both nonzero components remain in evidence and the net-zero cancellation is explicitly identified. |
| AT2-T08 | Cost changes with tendency inputs fixed | Reinforcing, corrective, and contradictory tendency components remain unchanged when only cost changes. |
| AT2-T09 | Cost remains in unshaped outcome feedback | Cost continues to affect or appear in the unshaped mechanism according to its approved configured mapping. |
| AT2-T10 | Equal-weight aggregation | Each eligible scenario contributes equally; hand-calculated aggregate matches production and independent reference. |
| AT2-T11 | Non-ESCALATE scenario exclusion | Adding/changing a non-ESCALATE scenario does not change tendency q aggregates or their denominators. |
| AT2-T12 | State bounds and saturation | State follows additive transition and clips exactly at configured lower/upper bounds. |
| AT2-T13 | No-feedback invariant | No-feedback state and held-out evaluation remain at baseline across active cycles. |
| AT2-T14 | Stable machine-readable IDs | Existing IDs serialize unchanged; approved display labels map consistently. |
| AT2-T15 | Primary/secondary endpoint separation | Primary computation includes only the paired unshaped/no-feedback late-window contrast; all tendency mechanisms remain secondary. |
| AT2-T16 | Independent validator tamper detection | Validator rejects altered or internally inconsistent artifacts, including a decision modification whose manifest checksum was recomputed. |
| AT2-T17 | Baseline deviation is descriptive only | Changing `d(t)` while holding approved evidence and weights fixed does not change any of the three tendency updates; `e(0)` and `d(t)` remain reported. |
| AT2-T18 | Paired design and fixed inputs | Across conditions and cycles, scenario inputs, potential outcomes, recommendation logic, authority, and the declared cohorts remain invariant; interaction and evaluation cohorts remain disjoint. |

Tests must use explicitly controlled fixtures or configuration. They must not tune parameters to guarantee a favorable trajectory. Passing these tests establishes mechanical criteria only; it does not establish the research hypothesis or authorize a formal run.

## 6. Unresolved protocol decisions and gates

The structural decisions in Decision Record 02 are approved. The following remain unfrozen and must not be invented by this traceability update:

| Unresolved item | Required resolution stage | Implementation/configuration implication | Formal execution implication |
|---|---|---|---|
| Benefit, cost, and binary adverse-event semantics; deterministic outcome/action mappings; risk-profile definitions | Final configuration before formal execution | A separately authorized implementation may use clearly labeled provisional values for engineering; values must be configurable and versioned. | Freeze and publish mappings before generating formal data. |
| Standardization references/scales, including binary adverse-event interpretation | Configuration finalization | Keep parameters explicit; no trajectory-based tuning. | Freeze before formal execution. |
| `w_r`, `w_c`, recommendation base scores/coefficients/tie-break, state bounds, clipping, and transition magnitudes | Configuration freeze | Structural formulas can be implemented parameterized after authorization; values remain provisional until frozen. | Freeze before formal data generation. |
| Interaction/evaluation cohort definitions and sizes; risk profiles; policy-sensitivity inclusion/assignment if retained | Evidence/configuration finalization | Do not infer subgroup exclusion or final cohort design from the current minimum configuration. | Freeze cohort generation and assignment before runs. |
| Active horizon, evaluation schedule, and late-window selection | Configuration freeze | Keep schedules configurable. | Freeze before formal runs; late-window TVD remains primary. |
| Decay formula/duration and external-reset interpretation | Configuration freeze | Keep branch rules versioned and configurable; do not call reset self-correction. | Freeze before formal execution. |
| Seed-block count and whether formal inference is intended; estimand and uncertainty procedure if so | Before formal data generation | Descriptive-only implementation is possible after authorization; do not add post hoc inference. | Separate approval required before data generation if inference is planned. |
| Final evidence schema, reporting field names, versions, counts, and validity checks | Before implementation acceptance and formal execution | This document states minimum semantic content, not final field names or file format. | Freeze schema and independent reconstruction requirements before formal runs. |
| Implementation authorization, protocol freeze, formal execution authorization | Separate explicit researcher decisions | This traceability contract grants none of these. | No formal data generation until separately authorized. |

No numerical choice may be made to create a visible or favorable trajectory or to guarantee recommendation divergence. Acceptance is based on invariant configuration/authority and reconstructable mechanics, not on the observed direction or magnitude of behavioral change.

## 7. Documentation consistency and history

- [Researcher Decision Record 02](researcher-decision-record-02.md) is authoritative for approved choices; this matrix operationalizes those choices as future acceptance criteria.
- Its implementation-authorization statement describes the status at that record's approval. The later Implementation Authorization 01-A explicitly authorizes the structural implementation documented here; it does not authorize protocol freeze or formal execution.
- [Design Revision v2](design-revision-v2-outcome-initiated-feedback.md) records the proposal that preceded approval. Where its former pending status differs, the decision record controls.
- [architecture.md](architecture.md), [provisional-parameters.md](provisional-parameters.md), and the original [acceptance-traceability.md](acceptance-traceability.md) preserve historical/current baseline-gated behavior and earlier decisions. Their differences from the approved v2 design are intentional and should remain visible until separately versioned updates are authorized.
- The current implementation and validator still reflect the earlier baseline-gated mechanism; this matrix does not claim v2 implementation or validator acceptance.
- The separate [Researcher Decision Review 02](researcher-decision-review-02.md) is supporting analysis, not an approval source.

No other document is modified by this task. The decision record's future-update note about this traceability document is resolved by this revision; historical documents may require separately authorized, versioned updates before implementation or formal execution.

## 8. Authorization boundary

Implementation Authorization 01-A separately authorizes the approved structural code changes and engineering validation represented here. This matrix and that authorization do not grant protocol freeze, formal experimental execution, or generation of research evidence. All numerical values and remaining methodological decisions stay under researcher authority; formal runs require separate explicit authorization.
