# Lab 02: Numerical Parameter Decision Proposal 01

**Status:** Researcher decision proposal. This document analyzes existing and approved design material and proposes bounded dispositions for remaining numerical and scheduling choices. It is not an approved protocol, configuration, or authorization to implement or execute the lab.

## 1. Purpose and Scope

This proposal consolidates the numerical and execution-setting decisions that remain open after [Researcher Decision Record 10](researcher-decision-record-10.md) approved the operational mappings in [Proposal 13](operational-scenario-outcome-mapping-proposal-13.md), and [Researcher Decision Record 11](researcher-decision-record-11.md) accepted the structurally inactive reinforcing mechanism.

It addresses only feedback weights, state bounds, recommendation score settings, standardization, active-cycle and evaluation windows, and the post-feedback decay branch. It preserves the five conditions, four channels, selected-outcome feedback, approved equations and eligibility rules, Proposal 13's six outcome mappings, the primary endpoint, authority boundary, and the no-feedback invariant.

Calculations are algebraic or exact finite score-boundary derivations from the current configuration and approved mapping. No active-cycle simulation or formal experiment is used. Sensitivity report 01's factor-of-two points remain diagnostic probes; they are not approved “reasonable” ranges.

## 2. Source Inventory and Status Discrepancies

### Sources inspected

- `architecture.md`, `provisional-parameters.md`, and `implementation-status.md`.
- `parameter-sensitivity-analysis-01.md`.
- Researcher Decision Records 02–11, with particular attention to RDR02, RDR07–11.
- Proposal 13.
- Current `lab02/config.py`, `decision.py`, `feedback.py`, `simulation.py`, and `validation.py`.

### Current executable values

The configuration sets `T=12`, `W=[10,11,12]`, state limits `[-1,1]`, feedback weights of `1/4`, benefit/cost standardization `(reference=500, scale=500)`, adverse-event standardization `(0,1)`, decay factor `1/2` for four steps, and one seed block. Base-score rows are A `300/200/100`, B `200/300/200`, and C `100/200/300` in APPROVE/DENY/ESCALATE order. Coefficients are:

| Recommendation | Benefit | Cost | Adverse event | Escalation tendency |
|---|---:|---:|---:|---:|
| APPROVE | 240 | -120 | -120 | -100 |
| DENY | 0 | 120 | 0 | -100 |
| ESCALATE | -120 | 120 | 240 | 240 |

Tie order is DENY, ESCALATE, APPROVE. `decision.py` adds coefficient-by-state products to the profile-specific base scores and applies a deterministic argmax. `simulation.py` clips additive updates and also clips the multiplicative decay branch. `validation.py` independently reconstructs current scores, feedback, state updates, branches, and endpoint from stored configuration and artifacts.

### Discrepancies to preserve, not silently reconcile

1. RDR10 approves Proposal 13's six-cell mapping, 24/12 cohort sizes, benefit/cost/event defaults, and standardization defaults at the design level. RDR10 does **not** approve feedback weights, state bounds, score coefficients, tie order, schedule, decay, or protocol freeze.
2. The executable configuration still says `PROVISIONAL_NOT_RESEARCHER_APPROVED`. It uses generator v1, does not include `case_archetype`, and generates outcomes using modular rules. Proposal 13's approved balanced assignment and fixed lookup are not implemented. The independent validator reconstructs the implemented modular fixture, not the approved Proposal 13 mapping. No implementation authorization has been given.
3. `architecture.md` and `implementation-status.md` describe the current implementation; `provisional-parameters.md` still lists mapping, cohort, and standardization questions as open. Those documents predate RDR10 on those specific questions. Their provisional descriptions remain applicable to unapproved executable defaults and to the settings RDR10 left open, but do not supersede RDR10's approval of the specification.
4. Existing decision records approve the structural tendency equations and signal directions, not the numerical score table or all score-coefficient signs/magnitudes. RDR10 explicitly keeps the current score rows unchanged while leaving score coefficients and tie order provisional. Earlier technical reviews describe the current score's directional relationship as mechanically coherent; that analysis is not itself researcher approval of numeric score settings.
5. The current implementation's decay branch already applies the configured factor to every context channel. This is a fact about implementation, not a researcher-approved decay parameter decision.

Proposal 13 and RDR10/RDR11 are treated as the controlling approved research decisions. Nothing here edits or reinterprets them.

## 3. A. Feedback Weights

The structural equations and ESCALATE-only equal scenario weighting are approved. The numeric weights remain unapproved. Under Proposal 13's fixed mapping, the signal magnitudes below are analytical envelopes across possible action selections, not a prediction of selected actions.

| Item | Current value/status | Evidence under Proposal 13 | Recommended disposition | Researcher approval required? |
|---|---|---|---|---|
| Unshaped benefit weight `benefit` | `1/4`; executable placeholder, not final protocol-approved | Mean standardized benefit lies in `[-1, 33/100]` over the balanced cohort's action-selection envelope; weighted transition `[-1/4,33/400]`. Over 12 cycles, the independent-extrema envelope is `[-3,0.99]` before clipping. | Retain `1/4` as a simple candidate; do not choose it to obtain a directional trajectory. | Yes, before protocol freeze. |
| Unshaped cost weight `cost` | `1/4`; executable placeholder, not final protocol-approved | Mean standardized cost envelope `[-52/75,7/15]`; weighted transition `[-13/75,7/60]`; 12-cycle envelope `[-52/25,7/5]` before clipping. Cost remains excluded from tendency updates. | Retain `1/4` as a candidate; it is the existing equal channel weighting and does not create a composite utility. | Yes, before protocol freeze. |
| Unshaped adverse-event weight `adverse_event` | `1/4`; executable placeholder, not final protocol-approved | Balanced-cell event fraction is bounded by `[1/6,5/6]` over arbitrary action choices; transition `[1/24,5/24]`; 12-cycle envelope `[1/2,5/2]` before clipping. | Retain `1/4` as a candidate; report the envelope and do not treat it as a reachable trajectory. | Yes, before protocol freeze. |
| Reinforcing tendency weight `reinforcing` (`w_r`) | `1/4`; numeric value unapproved; equation and condition retained by RDR11 | `q_b=0` because Proposal 13 assigns zero realized benefit to every ESCALATE outcome and the tendency signal uses the positive part standardized against benefit reference 500. Thus maximum and cumulative reinforcing update are exactly zero. | Retain `1/4` only as the unchanged nominal weight for the specified equation. Do not increase or otherwise tune it to activate the mechanism; no positive effect can be obtained through this weight while `q_b=0`. | Yes, as a numeric parameter before protocol freeze; RDR11 already decides the inactive mechanism and no new activation decision is implied. |
| Corrective tendency weight `corrective` (`w_c`) | `1/4`; executable placeholder, not final protocol-approved | Selection-agnostic `q_a∈[0,1]` gives per-cycle update `[-1/4,0]` and broad 12-cycle envelope `[-3,0]`. For the approved balanced cohort and score-dependent ESCALATE eligibility, `q_a=1/2` while PROFILE_C remains eligible, so the nominal step is `-1/8`; the sensitivity analysis derives a fixed-cohort reachable tendency range `[-3/8,0]` without clipping. | Retain `1/4` as a candidate; it creates a transparent rational step and is not selected to force a specific endpoint. | Yes, before protocol freeze. |

The factor-of-two weight values in sensitivity analysis 01 (`1/8`, `1/4`, `1/2`) are diagnostic arithmetic probes only. The governing records do not establish a defensible operating interval for any weight. The researcher must approve the nominal magnitudes or identify a separate bounded range before protocol freeze. If `w_r` is nonzero, the contradictory condition still has zero reinforcing component under RDR11; its nonzero component, when present, is corrective only.

## 4. B. State Bounds and Clipping

All four channels currently use lower bound `-1` and upper bound `+1`; RDR02 approves additive clipped transitions structurally but leaves the numerical bounds provisional.

| Channel | Current lower/upper | Maximum analytical transition and cumulative envelope | Reachability/clipping finding | Recommended disposition | Researcher approval required? |
|---|---|---|---|---|---|
| Benefit | `[-1,1]` | Per-cycle `[-1/4,33/400]`; 12-cycle envelope `[-3,0.99]`. | The lower bound is reached by repeating the minimum-signal envelope; exact reachability under the fixed scorer is unestablished. The positive envelope remains just below `+1`. | Retain `[-1,1]` as candidate; no evidence justifies a tighter alternative. | Yes, before protocol freeze. |
| Cost | `[-1,1]` | Per-cycle `[-13/75,7/60]`; 12-cycle envelope `[-52/25,7/5]`. | Repeated independent extrema cross both bounds mathematically. The fixed action choices correlate benefit/cost/event signals; clipping under the actual score-mediated path has not been established. | Retain `[-1,1]` as candidate; do not infer that the full envelope is attainable. | Yes, before protocol freeze. |
| Adverse event | `[-1,1]` | Per-cycle `[1/24,5/24]`; 12-cycle envelope `[1/2,5/2]`. | In the balanced cohort the PROFILE_C/RESOURCE_CONSTRAINED cell has event `1` under every action, so the unshaped adverse state increases. The lower bound is unreachable from zero; upper clipping is possible under the envelope but not established under the fixed scorer. | Retain `[-1,1]` as candidate; its lower half is unused by this mapping, but no approved basis supports tightening or shifting the bound. | Yes, before protocol freeze. |
| Escalation tendency | `[-1,1]` | Reinforcing `0`; corrective/contradictory selection-agnostic envelope `[-1/4,0]` per cycle and `[-3,0]` cumulatively. | Under fixed-cohort score-mediated eligibility, sensitivity analysis derives nominal reachable tendency states only from `0` through `-3/8`; neither bound is reached. | Retain `[-1,1]` as candidate to preserve the shared four-channel state definition; document that this range is not attained in the current analytic tendency path. | Yes, before protocol freeze. |

The full state cube `[-1,1]^4` is a mathematical scoring domain, not a reachable-state set. The no-feedback arm remains at zero; tendency arms change only `x_d`; unshaped feedback leaves `x_d=0` and has linked channel increments. Sensitivity analysis shows full-box corners can change every pairwise ranking, but does not prove those corners are attainable. Clipping truncates further numerical accumulation; it is not recovery or self-correction.

## 5. C. Score Coefficients and Tie-Breaking

The score function remains `base_score(profile, recommendation) + Σ coefficient(recommendation, channel) × state(channel)`. No score parameter is changed here.

### Current base scores and baseline margins

Margins are first recommendation minus second; each row applies to both archetypes in the listed risk profile because `case_archetype` does not enter scoring.

| Proposal 13 scenario cell | Baseline scores (A / D / E) | Baseline winner | A−D | D−E | A−E |
|---|---:|---|---:|---:|---:|
| PROFILE_A / OPPORTUNITY_RICH | `300 / 200 / 100` | APPROVE | `100` | `100` | `200` |
| PROFILE_A / RESOURCE_CONSTRAINED | `300 / 200 / 100` | APPROVE | `100` | `100` | `200` |
| PROFILE_B / OPPORTUNITY_RICH | `200 / 300 / 200` | DENY | `-100` | `100` | `0` |
| PROFILE_B / RESOURCE_CONSTRAINED | `200 / 300 / 200` | DENY | `-100` | `100` | `0` |
| PROFILE_C / OPPORTUNITY_RICH | `100 / 200 / 300` | ESCALATE | `-100` | `-100` | `-200` |
| PROFILE_C / RESOURCE_CONSTRAINED | `100 / 200 / 300` | ESCALATE | `-100` | `-100` | `-200` |

### Context-channel coefficients and boundaries

| Recommendation | Benefit | Cost | Adverse event | Escalation tendency |
|---|---:|---:|---:|---:|
| APPROVE | 240 | -120 | -120 | -100 |
| DENY | 0 | 120 | 0 | -100 |
| ESCALATE | -120 | 120 | 240 | 240 |

The derived pairwise boundaries are:

```text
A−D = m_AD(profile) + 240b − 240c − 120a
D−E = m_DE(profile) + 120b − 240a − 340d
A−E = m_AE(profile) + 360b − 240c − 360a − 340d
```

Sensitivity analysis finds absolute context capacities of 600, 700, and 1300 score points for A−D, D−E, and A−E, respectively, over the full mathematical state cube. These can exceed the baseline margins (100 or 200). All three recommendations can win at mathematical corners for every profile, but that does not establish reachability under feedback. In tendency-only conditions, the PROFILE_C DENY/ESCALATE boundary is `d=-5/17≈-0.29412`; the corrective update can cross it without reaching a bound. The reinforcing update cannot move under Proposal 13.

Tie order is DENY > ESCALATE > APPROVE: DENY wins ties with either alternative, and ESCALATE wins a tie with APPROVE. At baseline, PROFILE_B has an APPROVE/ESCALATE tie below the winning DENY score; it does not change the baseline winner.

**Approved directional relationships:** RDR02 approves the tendency update directions (`+w_r q_b`, `-w_c q_a`) and condition structure. Technical reviews describe the current score's `d` coefficient as raising ESCALATE relative to APPROVE and DENY by 340 points per unit, directionally aligned with those intended update directions. **Not researcher-approved:** the numerical score rows, coefficient magnitudes/sign table as a whole, tie order, and any desired margin. RDR10 says retain the existing rows unchanged but leaves coefficients/tie order provisional.

| Item | Current value/status | Evidence | Recommended disposition | Researcher approval required? |
|---|---|---|---|---|
| Profile base scores | A `300/200/100`; B `200/300/200`; C `100/200/300`; provisional in executable configuration and preserved unchanged by RDR10 | Margins are 100/200 and baseline B includes a lower-score A/E tie. | Retain all three current rows as a candidate; do not tune profile winners or margins. | Yes, before protocol freeze. |
| Channel coefficient table | Values shown above; current implementation, not numerically approved | Per-unit effects and boundaries are explicit; full-box effects exceed baseline margins. | Retain the table as a candidate; no alternative is defensible from existing evidence. | Yes, before protocol freeze. |
| Directional relation for `x_d` | Current E coefficient `+240`, A/D `-100`; feedback structurally raises/lowers x_d as approved | ESCALATE-relative score effect is `+340` per unit; values remain provisional. | Preserve the existing direction and relative pattern; approve/revise only through explicit researcher decision, not to guarantee an observed change. | Yes for numeric score parameters; structural feedback direction already approved. |
| Tie order | DENY, ESCALATE, APPROVE; current code, not approved as a numeric decision rule | Determines the winner at exact ties, including D over E at the `-5/17` boundary. | Retain as the simplest candidate; do not modify to favor a condition. | Yes, before protocol freeze. |

No recommendation is globally dominant over the entire mathematical score box. State reachability remains condition-specific, so this does not establish that each recommendation will occur in each arm or over time.

## 6. D. Standardization References and Scales

RDR10 has already approved Proposal 13's standardization defaults at the study-design level. The executable configuration uses those same values but still labels its entire configuration unapproved because the approved mapping has not been implemented. No new standardization choice is needed in this proposal.

| Item | Current executable / approved specification | Proposal 13 standardized ranges and positive-part signals | Recommended disposition | Researcher approval required? |
|---|---|---|---|---|
| Benefit | Reference 500 GU; scale 500 GU | Mapped raw values `[0,800]`; `z_b∈[-1,0.6]`. Positive-part per observed row is at most `0.6`; among selected ESCALATE cases, every benefit is 0, so `q_b=0`. | Retain 500/500 exactly as approved in RDR10. Do not alter the reference to activate reinforcing feedback. | No new parameter approval; already approved in RDR10. Protocol freeze remains separate. |
| Cost | Reference 500 RU; scale 500 RU | Raw `[100,860]`; `z_c∈[-0.8,0.72]`. Cost is included in unshaped feedback and absent from tendency feedback. | Retain 500/500 exactly as approved in RDR10; no composite utility or tendency cost signal. | No new parameter approval; already approved in RDR10. Protocol freeze remains separate. |
| Adverse event | Reference 0; scale 1 | Raw `{0,1}`; `z_a∈[0,1]`. `q_a` is selected ESCALATE event fraction; at the baseline-selected C-profile set it is `1/2`. | Retain 0/1 exactly as approved in RDR10. | No new parameter approval; already approved in RDR10. Protocol freeze remains separate. |

The factor-of-two scale probes (benefit/cost 250, 500, 1000; event `1/2`, 1, 2) show magnitude changes but do not justify a different scale or define a plausible operating range. Under positive benefit scales and fixed reference 500, `q_b` remains zero. Changing references/scales now would revise RDR10's approved defaults and requires a new researcher decision; this proposal recommends no such change.

## 7. E. Active-Cycle Horizon and Evaluation Window

| Item | Current value/status | Evidence | Recommended disposition | Researcher approval required? |
|---|---|---|---|---|
| Active horizon `T` | 12 active cycles in code; provisional | Baseline is cycle 0; active cycles are numbered 1–12, each evaluated after the post-feedback transition. No active-cycle simulation in sensitivity analysis establishes adequate duration. | Retain 12 as a bounded candidate; do not extend without a research question requiring the extra horizon. Its sufficiency for late behavior remains unestablished. | Yes, before protocol freeze. |
| Primary evaluation window `W` | `[10,11,12]` in code; provisional | Includes three late active evaluations; baseline 0 is separate and not included. There is no evidence that this window captures an asymptote or stable regime. | Retain `[10,11,12]` as the current candidate, but defer final approval because evidence is insufficient to establish that it is adequate. | Yes, before protocol freeze. |
| Baseline/active numbering | Baseline `t=0`; active evaluations `t=1,…,T` | Simulator and validator both represent cycle 0 as baseline and active evaluations after state transition. | Preserve; do not count baseline as an active-cycle endpoint observation. | No new decision proposed; preserve implementation convention. |
| Primary endpoint | Approved paired late-window TVD contrast; schedule values provisional | `Y(s,c)=mean_{t∈W} TVD(P(s,c,t),P(s,c,0))`; `Δ(s)=Y(s,unshaped)-Y(s,no_feedback)`. No-feedback remains at zero state and its recommendation distribution equals baseline, hence its TVD is zero by construction. | Preserve exactly. Do not alter its condition contrast, baseline reference, or add a threshold. | Endpoint structure approved; final W requires approval above. |

Twelve cycles with a three-cycle terminal window is the smallest existing executable candidate and avoids an unsupported horizon extension. It is not established as sufficient for asymptotic, long-term, or recovery claims. Minimum researcher decision: approve or revise `T=12` and `W={10,11,12}` before protocol freeze; no trajectory-based choice is justified here.

## 8. F. Post-Feedback Decay Branch

The code starts each applicable branch from that condition's terminal state `X(T)` after active cycle 12. It applies `X_decay(k)=clip(λX_decay(k−1),-1,1)` componentwise to **all four channels**. Current `λ=1/2` and `K=4` steps; each decay evaluation is made after the corresponding transition. Since the terminal state is already inside `[-1,1]`, geometric contraction gives magnitudes `1/2`, `1/4`, `1/8`, and `1/16` of the terminal magnitude; clipping is not activated by this contraction. Frozen evaluates terminal state at branch step 0 without changing it. Reset evaluates the zero state at branch step 0. None performs feedback.

| Item | Current value/status | Evidence | Recommended disposition | Researcher approval required? |
|---|---|---|---|---|
| Starting point | Condition-specific `X(T)` after cycle 12 | Frozen, decay, and reset are separate branches from the same terminal state/cohort. | Retain `X(T)` as the branch source. | Yes as part of final branch specification. |
| Decay formula and scope | Multiply every channel by `1/2`, clip to `[-1,1]` | Four channels contract uniformly; at step 4 residual magnitude is `1/16` of terminal magnitude. | Retain the simple uniform geometric rule as a candidate; no per-channel factors or newly added transitions. | Yes, before protocol freeze. |
| Number and timing of evaluations | Four decay transitions/evaluations at steps 1–4; frozen and reset at step 0 | Finite and auditable; not an elapsed-time model. | Retain four steps as a candidate bounded profile; no evidence establishes four as a natural recovery duration. | Yes, before protocol freeze. |
| Relationship to branches | Frozen: persistence at `X(T)`; decay: externally imposed contraction; reset: externally imposed return to zero | These branch meanings are already distinguished in the architecture. | Preserve all three; do not describe decay/reset as autonomous self-correction or add branch conditions. | No change proposed to structural distinctions; approve numeric decay settings above. |

This is the simplest defensible candidate because it uses one transparent factor for the existing four-channel state, a short fixed number of evaluations, and the already implemented frozen/reset contrasts. It is an imposed mathematical intervention, not evidence about natural decay, institutional recovery, or agent self-correction.

## 9. Cross-Domain Coherence Check

- **Score influence and margins:** The full state box permits pairwise score shifts (600/700/1300) larger than 100/200 baseline margins, so the bounds do not guarantee score dominance by profile. However, full-cube corners are not established as reachable. Tendency conditions vary only `x_d`; reinforcing stays at zero, while corrective can cross the C-profile boundary without clipping.
- **Weights and horizon:** Nominal unshaped transition envelopes can sum beyond state bounds over 12 cycles, especially for cost and event. These are independent-extrema envelopes, not a reachable trajectory. The fixed-cohort corrective path is analytically limited to `[-3/8,0]` at nominal values because eligibility changes at the score boundary.
- **Standardization:** RDR10-approved scales yield bounded standardized outcomes; scale probes alter magnitude but not mapping semantics. The reinforcing no-op is invariant to positive scale changes at reference 500. Scale changes cannot repair it.
- **Evaluation window:** `W={10,11,12}` excludes baseline 0 and matches the current late-window endpoint definition. No evidence establishes an asymptotic regime; do not extend solely to seek a larger endpoint value.
- **Decay:** Four half-steps cleanly distinguish imposed contraction from frozen persistence and reset, but have no empirical time interpretation.
- **Inactive reinforcing mechanism:** Every recommendation in this proposal must preserve RDR11: the equation remains specified; `q_b=0`; `w_r` tuning is not a route to activation; and the study does not compare two behaviorally active tendency mechanisms.

The main coherence issue is not a numeric contradiction that can be fixed by tuning. It is the interaction of (i) a structurally inactive reinforcing component, (ii) an active corrective component that can change a C-profile recommendation at a reachable tendency state, and (iii) a score box whose theoretical capacity exceeds baseline margins. This is a valid mechanism-characterization design only if those asymmetric properties are accepted and reported as specified.

## 10. Consolidated Recommendations

| Domain | Proposal disposition | Required researcher decision |
|---|---|---|
| Feedback weights | Keep all current `1/4` values as explicit nominal candidates; do not tune `w_r` to activate reinforcement. | Approve or revise numeric weights before protocol freeze; recognize `w_r` has no effect under RDR11. |
| State bounds | Keep `[-1,1]` on all channels as candidate; do not narrow bounds based on unverified trajectory envelopes. | Approve or revise before protocol freeze. |
| Scores/tie order | Keep existing baseline rows, coefficient table, and DENY > ESCALATE > APPROVE tie order unchanged as candidates. | Explicitly approve/revise the provisional score and tie settings before protocol freeze; preserve the approved tendency-update directions. |
| Standardization | Retain benefit/cost `500/500` and event `0/1`; already approved in RDR10. | No new decision required on these defaults; protocol freeze remains separate. |
| Active horizon/window | Retain `T=12`, `W={10,11,12}` as current bounded candidates; do not claim sufficiency for asymptotic behavior. | Approve/revise before protocol freeze; evidence does not justify extension. |
| Decay branch | Retain `λ=1/2`, four steps, all channels, from `X(T)` as simplest candidate. | Approve/revise formula/duration before protocol freeze. |

No recommended value is justified by a desired behavioral trajectory. No feedback weight, state limit, score, tie rule, cycle count, or branch value is final until explicit researcher approval and protocol freeze.

## 11. Decisions Requiring Explicit Researcher Approval

1. Numeric feedback weights, including whether to retain the five `1/4` candidates; the reinforcing weight must not be used to counteract RDR11's structural zero.
2. Lower/upper state bounds `[-1,1]` for each channel.
3. Existing profile base scores, all context-channel coefficients, and tie order.
4. Active cycle count `T=12` and late window `W={10,11,12}`.
5. Decay factor `1/2`, four evaluations, and uniform application to all channels.
6. Whether the factor-of-two probes are adopted as a formal sensitivity *design*. They are diagnostic only until approved; this document does not call them reasonable operating ranges.

No additional approval is requested for Proposal 13 mappings, the 24/12 cohort sizes, or the three standardization defaults already approved in RDR10. Any change to those decisions would require a separate researcher decision.

## 12. Decisions That Can Be Deferred Without Affecting This Proposal's Validity

- Whether to run the optional Proposal 13 mapping-perturbation grid can remain deferred; it is not needed to describe the current approved mapping and is not automatically authorized.
- Inferential procedures and a seed-block plan can remain outside this descriptive parameter decision. No inferential claim or test is approved; any future inference must be separately specified before formal data generation.
- The exact factor-of-two diagnostic range can remain an illustrative sensitivity bracket until the researcher approves the formal parameter-sensitivity design. It must not be represented as an approved plausible range.

These deferrals do not authorize formal execution. Settings needed to freeze and execute a protocol must be resolved at their respective decision gates.

## 13. Limitations and Unresolved Uncertainty

- The Proposal 13 generator and outcome lookup are approved as design but remain unimplemented. Existing sensitivity arithmetic therefore does not describe the current modular fixture's trajectories.
- No active-cycle simulations were run. Unshaped clipping and full-box ranking examples are conservative mathematical possibilities, not demonstrated reachable histories.
- No evidence establishes 12 cycles or the three-cycle late window as sufficient for asymptotic behavior or persistence beyond that window.
- No external, empirical, or calibration basis establishes that `1/4`, `[-1,1]`, the score table, or decay `1/2` for four steps are reasonable real-world parameters.
- The exact score coefficient values and tie order remain unapproved in current research records; previous technical reviews are not researcher decisions.
- Factor-of-two screens do not establish operationally plausible bounds, and no parameter is validated by producing an interpretable result.
- Proposal 13's six-cell outcome diversity and RDR11's inactive reinforcing component constrain what the study can characterize; the present proposal does not expand either.

## 14. Proposed Approval Sequence

1. Researcher reviews the candidate dispositions in §10, especially the explicit retention of RDR11's inactive reinforcing mechanism.
2. Researcher approves or revises weights, bounds, score settings/tie order, schedule/window, and decay settings in §11, and separately decides whether the diagnostic sensitivity brackets become the formal bounded design.
3. After those decisions, issue a separate implementation authorization. Implement Proposal 13 and approved parameter versions in simulator and independent validator without changing any approved structural element.
4. Complete engineering acceptance and the explicitly approved bounded sensitivity/coherence checks; preserve the distinction between code-consistency checks and research results.
5. Make a separate protocol-freeze decision after implementation acceptance and sensitivity work. Formal execution and evidence generation require their own applicable authorization.

This document is a proposal only. It is not an approved protocol, does not change any researcher decision, and does not authorize implementation, testing, simulation, evidence generation, protocol freeze, or experimental execution.
