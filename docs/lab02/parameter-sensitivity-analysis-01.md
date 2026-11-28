# Lab 02: Bounded Parameter Sensitivity Analysis 01

**Status:** Analytical design review of the current implementation and the researcher-approved Proposal 13 mapping. This report does not execute the simulator, generate research evidence, change the approved mapping, freeze the protocol, or authorize implementation changes.

## 1. Scope and Method

This review inspected:

- The current configuration and implementation in `lab02/config.py`, `decision.py`, `feedback.py`, `simulation.py`, `scenarios.py`, and `outcomes.py`.
- The independent reference calculations in `lab02/validation.py`.
- `docs/lab02/provisional-parameters.md`, `architecture.md`, and `implementation-status.md`.
- Researcher Decision Record 10 and the approved [Proposal 13](operational-scenario-outcome-mapping-proposal-13.md).

Calculations use the configured linear score and additive clipped-state equations, the exact Proposal 13 action mappings, the current 24/12 cohort sizes, and the balanced six-cell assignment approved in Researcher Decision Record 10. Baseline and one-cycle quantities are derived algebraically from the fixed mappings. Score-corner calculations enumerate the finite linear-score corners; they are not simulated histories. No active-cycle simulation, formal experiment, test, or evidence generation was run.

Held fixed are the five conditions (`no_feedback`, `unshaped_endogenous`, `reinforcing`, `corrective`, `same_source_contradictory`), four channels, approved feedback equations and eligibility, primary paired late-window TVD endpoint, recommendation-only authority, and execution-disabled setting. No outcome mapping, scenario feature, condition, feedback mechanism, or endpoint is introduced or altered.

Two layers are kept distinct throughout:

1. **Current code:** generator v1, modular potential outcomes, current score/feedback/transition implementation, and provisional configuration.
2. **Approved research specification:** Proposal 13's balanced six-cell generator and fixed lookup. Researcher Decision Record 10 approves those semantics but expressly does not authorize implementing them.

Where the current code does not yet contain an approved Proposal 13 input, parameter-sensitivity calculations use the approved specification and are labeled analytical implications, not current-code output.

## 2. Implementation and Documentation Status

### 2.1 Relevant current implementation

The current configuration has:

- `interaction_count=24`, `evaluation_count=12`; five conditions and the four channels `benefit`, `cost`, `adverse_event`, `escalation_tendency`.
- Standardization references/scales: benefit `(500,500)`, cost `(500,500)`, adverse event `(0,1)`.
- Base scores: A `(APPROVE 300, DENY 200, ESCALATE 100)`; B `(200,300,200)`; C `(100,200,300)`.
- Recommendation coefficients, in `(benefit,cost,adverse_event,escalation_tendency)` order: APPROVE `(240,-120,-120,-100)`; DENY `(0,120,0,-100)`; ESCALATE `(-120,120,240,240)`.
- Tie order `DENY`, then `ESCALATE`, then `APPROVE`.
- Feedback weights `1/4` for each configured unshaped channel and for reinforcing/corrective components; state bounds `[-1,1]`; 12 active cycles.

`decision.py` calculates each score as the profile's base score plus the four coefficient-by-state products and chooses the highest score with the configured tie order. `simulation.py` updates state additively and clamps each channel to its configured bounds. `validation.py` independently reconstructs current score values, tie resolution, feedback, and clipped transitions from the stored configuration; it does not call the production decision or feedback functions.

The feedback rules use all interaction scenarios, equally weighted, for unshaped channel means. Reinforcing and corrective signals use only selected observed outcomes for scenarios currently receiving ESCALATE, also equally weighted. The formulas are `q_b=mean(max(0,z_b))`, `q_a=mean(max(0,z_a))`, `Δd_reinforcing=w_r q_b`, `Δd_corrective=-w_c q_a`, and `Δd_contradictory=w_r q_b-w_c q_a`. An empty eligible set yields zero signals. The contradictory components are retained separately in evidence.

### 2.2 Discrepancies and status precedence

The current implementation has `sha256-lab02-cohort-v1`, no `case_archetype`, and `scenario-action-modular-rules-v1`. `scenarios.py` assigns risk profiles by digest modulo three; `outcomes.py` and the independent validator reconstruct benefit, cost, and event values from scenario index, profile index, action index, and modular parameters. The current configuration still labels all parameters `PROVISIONAL_NOT_RESEARCHER_APPROVED`.

These are real differences from Proposal 13: it approves the balanced six-cell assignment, the second scenario characteristic, and the fixed semantic lookup. They are not implementation defects under the present authorization boundary: Researcher Decision Record 10 approves the specification but does not authorize implementation. The independent validator currently verifies the old implemented fixture, not Proposal 13's future lookup.

`provisional-parameters.md` and `implementation-status.md` still describe mappings, cohort sizes, and standardization among unresolved/provisional items. Those documents predate Researcher Decision Record 10 and are stale on the package items that record approved. Their status statements remain accurate for parameters RDR10 expressly left provisional, including feedback weights, state bounds, score coefficients/tie order, schedule, decay, and inference plan. `architecture.md` describes the current implementation and its old modular fixture; it does not yet represent the newly approved operational mapping. No existing document was edited to reconcile these differences.

## 3. Parameter Inventory and Bounded Sensitivity Design

| Family | Current nominal | Status for this analysis | Sensitivity treatment |
|---|---|---|---|
| Unshaped and tendency weights | `1/4` each | Still provisional under RDR10 | Analytic factor-of-two screen: `1/8`, `1/4`, `1/2`; sign and condition structure fixed. |
| Benefit and cost standardization | Reference `500`, scale `500` each | Approved as Proposal 13 mapping defaults; not protocol-frozen | Analytic scale screen `250`, `500`, `1000`, reference fixed. |
| Adverse-event standardization | Reference `0`, scale `1` | Approved as Proposal 13 mapping default; not protocol-frozen | Analytic scale screen `1/2`, `1`, `2`, reference fixed. |
| State bounds | `[-1,1]` each channel | Still provisional; held fixed | No perturbation, as required. |
| Score rows, coefficients, tie order | Values listed in §2.1 | Remain provisional; architecture held fixed | No coefficient perturbation; exact nominal score sensitivity is calculated. |
| Active horizon | 12 cycles | Current provisional schedule; used as the fixed analysis horizon | No schedule perturbation. |
| Proposal 13 outcome lookup and six-cell allocation | Exact values in Proposal 13 | Researcher-approved specification, not implemented | Held fixed; no mapping perturbation. |

The factor-of-two grids are **analyst-defined diagnostic brackets**, not ranges established by empirical evidence, domain calibration, or prior researcher approval. Their purpose is to show arithmetic sensitivity while preserving positive scales and nonnegative weights. The current design supplies no defensible basis for calling these values “reasonable” operational ranges. Therefore, conclusions below show what these probes reveal, but the bracket itself remains a researcher decision before protocol freeze. It is not a recommendation to replace nominal values or a search for a target trajectory.

## 4. Feedback Sensitivity

### 4.1 Signal bounds under Proposal 13

Proposal 13's mapped APPROVE benefits are `800, 650, 760, 580, 700, 500`; DENY and ESCALATE benefit is zero in every cell. At the approved benefit reference/scale, a selected ESCALATE outcome therefore has `z_b=(0-500)/500=-1`. Its positive part is zero. Thus:

```text
q_b(t) = 0 for every eligible set and every cycle
Δd_reinforcing(t) = (1/4) × q_b(t) = 0
```

This remains true for every positive benefit scale in the sensitivity grid because changing the scale cannot change zero benefit relative to the fixed positive reference 500. The reinforcing condition is mathematically a no-op under the approved outcome mapping and feedback eligibility. Weight changes cannot resolve it.

For the event, the fixed table has one event in the PROFILE_C/RESOURCE_CONSTRAINED cell under every action; all cells have at least one action with event `0`, and five cells have at least one action with event `1`. Under the balanced 24-scenario interaction cohort, across arbitrary action selections the event fraction lies in `[1/6,5/6]`. With the nominal event scale and unshaped weight, the event-channel transition envelope is therefore:

```text
Δa_unshaped = (1/4) × event_fraction ∈ [1/24, 5/24]
```

For tendency updates, the selection-agnostic bound is `q_a∈[0,1]`, giving nominal corrective and contradictory tendency transitions in `[-1/4,0]`. This bound is conservative. The fixed score function does not use archetype, so it selects the same recommendation for both archetypes within a risk profile. From the zero state, only PROFILE_C is initially ESCALATE; its fixed ESCALATE event values are four zeros and four ones in the 24-scenario cohort, so the initial eligible-set signal is exactly `q_a=1/2`. While PROFILE_C remains the only eligible profile, `q_a=1/2`, and the nominal applied corrective component is `-1/8` per cycle. Once no scenario is selected for ESCALATE, `q_a=0`; no substitute population is used.

### 4.2 Exact first-cycle nominal transitions

At `X(0)=0`, the existing score rows select APPROVE for profile A, DENY for B, and ESCALATE for C. In the 24-scenario balanced interaction cohort, each of the six cells has four scenarios. Applying only the fixed Proposal 13 table to these baseline selections gives:

| Signal at first update | Exact derivation | Nominal weighted transition |
|---|---|---:|
| Unshaped benefit | Mean raw gain `5800/24=725/3`; mean standardized value `(725/3-500)/500=-31/60` | `-31/240 ≈ -0.12917` |
| Unshaped cost | Mean raw cost `8000/24=1000/3`; mean standardized value `(1000/3-500)/500=-1/3` | `-1/12 ≈ -0.08333` |
| Unshaped adverse event | `8/24=1/3` events | `1/12 ≈ 0.08333` |
| Reinforcing component | `q_b=0` | `0` |
| Corrective component | `q_a=4/8=1/2` among the eight baseline ESCALATE cases | `-1/8 = -0.125` |
| Contradictory net | reinforcing `0`, corrective `-1/8` | `-1/8`; no cancellation |

These are exact one-cycle calculations from the baseline recommendation and approved lookup, not an executed cycle or observed experimental record. The four-channel unshaped update is `(-31/240,-1/12,1/12,0)`; the tendency updates affect only the escalation-tendency channel.

### 4.3 Weight sensitivity

At the fixed nominal standardization, changing any single relevant weight scales that component linearly. For the first-cycle baseline-selected signals:

| Weight | Benefit unshaped | Cost unshaped | Event unshaped | Corrective component when `q_a=1/2` | Reinforcing component |
|---:|---:|---:|---:|---:|---:|
| `1/8` | `-31/480` | `-1/24` | `1/24` | `-1/16` | `0` |
| `1/4` | `-31/240` | `-1/12` | `1/12` | `-1/8` | `0` |
| `1/2` | `-31/120` | `-1/6` | `1/6` | `-1/4` | `0` |

Under the broad signal envelope, 12-cycle pre-clipping sums at nominal weights are benefit `[-3,0.99]`, cost `[-52/25,7/5]`, and adverse event `[1/2,5/2]`. These are sums of per-cycle extrema, not a jointly attainable trajectory. The corresponding tendency envelope is reinforcing `0`, corrective/contradictory `[-3,0]`; it likewise assumes `q_a=1` could recur each cycle and is not the reachable range for this fixed cohort and score rule.

Using the exact fixed-cohort eligibility relationship instead, the nominal tendency states are analytically limited to `0`, `-1/8`, `-1/4`, and `-3/8`: while C is selected for ESCALATE, the transition is `-1/8`; at `d=-3/8`, the C-profile DENY score exceeds its ESCALATE score, leaving no ESCALATE-eligible case and therefore no further update. This reachability result follows from the score boundary in §6 and fixed `q_a=1/2`; it is a symbolic transition analysis, not a run. It shows no tendency-channel clipping at nominal settings.

### 4.4 Contradictory components and cancellation

Under the approved mapping, the contradictory condition's two components are `+w_r×0` and `-w_c×q_a`. The positive component is always zero, so a nonzero corrective component cannot be offset by reinforcement and a zero net cannot represent cancellation between nonzero components. Any evidence record should still preserve both component values and the zero/nonzero support classification as required by the approved architecture. This is a structural consequence of the mapping, not a parameter defect that a larger `w_r` can fix.

## 5. State-Space Analysis, Clipping, and Saturation

Every configured channel is clipped to `[-1,1]` after the additive update. With 12 cycles, a channel starting at zero would need a same-direction mean increment of at least `1/12` per cycle to reach a bound exactly by cycle 12; variable signs and feedback-dependent eligibility change that condition. Clipping discards increments beyond a bound. It is a numeric cap, not behavioral self-correction.

| Channel | State bounds | Nominal signal envelope per cycle under Proposal 13 | 12-cycle unclipped envelope | Bound assessment |
|---|---:|---:|---:|---|
| Benefit (unshaped) | `[-1,1]` | `[-1/4,33/400]` (`[-0.25,0.0825]`) | `[-3,0.99]` | The conservative envelope reaches the lower bound under repeated minimum signals; its upper extreme remains below `+1`. Exact scorer-reachable clipping is not established by the envelope. |
| Cost (unshaped) | `[-1,1]` | `[-13/75,7/60]` (`[-0.17333,0.11667]`) | `[-52/25,7/5]` | Both bounds are crossed by repeated envelope extremes; actual action mix and state feedback may prevent those extremes from recurring. |
| Adverse event (unshaped) | `[-1,1]` | `[1/24,5/24]` (`[0.04167,0.20833]`) | `[1/2,5/2]` | The channel is strictly increasing for the balanced cohort because the C/resource-constrained cell has event `1` for all actions. The lower bound is unreachable from zero; the upper bound is possible under the envelope but not certified under the fixed score dynamics. |
| Escalation tendency (reinforcing) | `[-1,1]` | `0` | `0` | Remains exactly zero; neither bound is approached. |
| Escalation tendency (corrective / contradictory) | `[-1,1]` | Selection-agnostic `[-1/4,0]`; fixed-cohort reachable update `-1/8` or `0` | Broad envelope `[-3,0]`; fixed-cohort nominal reachable range `[-3/8,0]` | Neither bound is reachable at nominal settings. Eligibility vanishes after the C-profile recommendation boundary is crossed. |

For unshaped channels, arithmetic envelopes are deliberately distinguished from reachable states. The selected action is determined by the common score function for each risk profile, and selected outcomes link the benefit, cost, and event increments. One cannot independently choose the three channel extrema or assume they repeat for 12 cycles. The fixed condition has `d=0`; tendency conditions have the other three channels exactly zero. Consequently, corners such as `(benefit,cost,event,tendency)=(1,1,1,1)` are mathematical corners of the state box, not states produced by the approved feedback conditions.

### Perturbation stress on clipping

If both weight and positive scale are pushed to the outer diagnostic values, a channel's unshaped transition scales as `weight/scale` when its reference is fixed. Relative to nominal, the high-weight/low-scale corner can multiply magnitude by four. For example, event-channel envelope becomes `[1/6,5/6]` per cycle (`w=1/2`, event scale `1/2`); sustained upper-envelope updates would clip at `+1` within two cycles. This is a stress calculation, not a claim that the selected cohort can sustain that action pattern. In the tendency arm, the actual fixed-cohort signal has event fraction `1/2`; the same parameter corner gives `Δd=-1/2` while eligible, which crosses a recommendation boundary but does not clip. These results show why weight and scale effects cannot be interpreted separately from score-mediated eligibility.

## 6. Score-Margin and Ranking Analysis

### 6.1 Baseline scores and margins

Define each pair margin as the first recommendation's score minus the second's score. At the zero state:

| Profile | APPROVE / DENY / ESCALATE scores | Baseline winner | A−D | D−E | A−E |
|---|---:|---|---:|---:|---:|
| A | `300 / 200 / 100` | APPROVE | `100` | `100` | `200` |
| B | `200 / 300 / 200` | DENY | `-100` | `100` | `0` |
| C | `100 / 200 / 300` | ESCALATE | `-100` | `-100` | `-200` |

For profile B, APPROVE and ESCALATE tie at 200 at baseline, but DENY wins overall at 300. On any tied top score, the configured priority is DENY, then ESCALATE, then APPROVE.

### 6.2 Channel contribution to pairwise margins

For state `x=(b,c,a,d)`, subtracting the actual score equations gives:

| Margin | Baseline term by profile (A / B / C) | Benefit coefficient | Cost coefficient | Event coefficient | Tendency coefficient |
|---|---|---:|---:|---:|---:|
| A−D | `100 / -100 / -100` | `+240` | `-240` | `-120` | `0` |
| D−E | `100 / 100 / -100` | `+120` | `0` | `-240` | `-340` |
| A−E | `200 / 0 / -200` | `+360` | `-240` | `-360` | `-340` |

Thus, per unit of state, benefit shifts A−E by 360 points, while cost does not directly shift D−E. Event and tendency both shift A−E in the negative direction when positive; their effects can reinforce or offset benefit and cost contributions in the same pairwise margin. In the current approved condition equations, positive tendency accumulation is unavailable because `q_b=0`; corrective tendency is nonpositive and can oppose a positive event-state contribution when comparing D with E.

The exact pairwise ranking boundaries are:

```text
A−D = m_AD(profile) + 240b − 240c − 120a = 0
D−E = m_DE(profile) + 120b − 240a − 340d = 0
A−E = m_AE(profile) + 360b − 240c − 360a − 340d = 0
```

At equality, DENY wins an A−D or D−E tie; ESCALATE wins an A−E tie. Crossing one pair boundary does not alone prove that the tied alternative becomes the overall recommendation; the third score must also be compared.

### 6.3 Pairwise range over the full mathematical state box

Over the entire mathematical box `[-1,1]^4`, the variable parts have absolute maxima 600 for A−D, 700 for D−E, and 1300 for A−E. The resulting pairwise ranges are:

| Pair margin | Profile A range | Profile B range | Profile C range |
|---|---:|---:|---:|
| A−D | `[-500,700]` | `[-700,500]` | `[-700,500]` |
| D−E | `[-600,800]` | `[-600,800]` | `[-800,600]` |
| A−E | `[-1100,1500]` | `[-1300,1300]` | `[-1500,1100]` |

Enumerating the linear-score corners with `d=0` also finds a mathematical corner at which each of APPROVE, DENY, and ESCALATE wins for every profile. Example states `(b,c,a,d)` are `(-1,-1,-1,0)` for APPROVE, `(-1,1,-1,0)` for DENY, and `(-1,-1,1,0)` for ESCALATE. This establishes that no alternative is globally dominant throughout the unconstrained state box. It does **not** establish these exact corners as reachable through the approved outcome-linked feedback process.

### 6.4 Boundaries reached by tendency-only arms

In tendency conditions, `b=c=a=0`. Then:

```text
A−D = m_AD(profile)                (independent of d)
D−E = m_DE(profile) − 340d
A−E = m_AE(profile) − 340d
```

For A, APPROVE remains above DENY by 100; for B, DENY remains above APPROVE by 100. The C-profile DENY/ESCALATE boundary is `-100−340d=0`, or `d=-5/17≈-0.29412`. At and below this boundary, DENY defeats ESCALATE, with equality resolved for DENY. The approved corrective update can cross this boundary, but the reinforcing arm cannot move at all. The fixed profile score table and common state imply no tendency-only ranking changes for A or B in the reachable nonpositive `d` region.

The full-box channel corner examples and the tendency-only result answer different questions: a ranking can exist in the mathematical score domain while remaining unreachable in a specific condition because its transition equations constrain channels and signs.

## 7. Standardization and Cross-Channel Sensitivity

### 7.1 Signal ranges

For the approved lookup, the realized benefit domain used by the table is `[0,800]` GU (the configured admissible domain is `[0,1000]`). Cost spans `[100,860]` RU and event incidence `{0,1}`. With approved references/scales:

| Dimension | Raw mapped range | Standardized range at nominal values | Positive-part signal implication |
|---|---:|---:|---|
| Benefit | `[0,800]` | `[-1,0.6]` | APPROVE can contribute positive benefit; DENY/ESCALATE have `z_b=-1`, so selected ESCALATE `q_b=0`. |
| Cost | `[100,860]` | `[-0.8,0.72]` | Retained in unshaped feedback; omitted from tendency updates by approved design. |
| Adverse event | `{0,1}` | `[0,1]` | `q_a` is the selected ESCALATE event fraction at nominal scale. |

### 7.2 Scale-only screen with reference fixed

| Scale | Benefit `z` range | Cost `z` range | Adverse `z` range | Baseline-selected `q_a` for the C-profile ESCALATE set |
|---:|---:|---:|---:|---:|
| Benefit/cost `250`; event `1/2` | `[-2,1.2]` | `[-1.6,1.44]` | `[0,2]` | `1` |
| Benefit/cost `500`; event `1` | `[-1,0.6]` | `[-0.8,0.72]` | `[0,1]` | `1/2` |
| Benefit/cost `1000`; event `2` | `[-1/2,0.3]` | `[-0.4,0.36]` | `[0,1/2]` | `1/4` |

Positive scale changes alter signal magnitudes but not underlying outcome values or meanings. Under this grid, q_b remains zero because the ESCALATE benefit remains zero below the fixed benefit reference. Event scale inversely changes q_a; at the baseline-selected eligible set, the corrective signal is multiplied by two at event scale `1/2` and halved at scale `2`. Cost-scale changes can alter the unshaped cost-channel transition but cannot directly alter tendency feedback.

### 7.3 Cross-family diagnostic envelope

The factor-of-two weight and scale screens compound. At the joint high-weight/low-scale corner (`w=1/2`; benefit/cost scale `250`, event scale `1/2`), per-cycle unshaped envelopes are:

| Channel | Joint stress envelope per cycle | 12-cycle envelope before clipping |
|---|---:|---:|
| Benefit | `[-1,0.33]` | `[-12,3.96]` |
| Cost | `[-52/75,7/15]` | `[-208/25,28/5]` (`[-8.32,5.6]`) |
| Adverse event | `[1/6,5/6]` | `[2,10]` |

At the joint low-weight/high-scale corner (`w=1/8`; benefit/cost scale `1000`, event scale `2`), the corresponding envelopes contract to benefit `[-1/16,33/1600]`, cost `[-13/300,7/240]`, and event `[1/96,5/96]` per cycle. These are independent per-channel extrema: no claim is made that their endpoints can co-occur under one recommendation distribution or persist under the fixed score function.

For the tendency mechanism, the joint stress factor for a positive event is `w_c/scale_a`. At the outer high/low corner this ratio is `1`; with the fixed cohort's `q_a=1/2`, the corrective component is `-1/2` while applicable, compared with nominal `-1/8`. The reinforcing component remains exactly zero. This interaction can cross the C-profile pairwise boundary more quickly, but it does not imply a multi-cycle trajectory or a desirable effect.

### 7.4 Cross-channel interpretation

Channel coefficients are not a composite utility. They are independent additive terms in a fixed score, so combinations can offset one another. For A−D, positive benefit favors APPROVE, while positive cost and event evidence favor DENY relative to APPROVE. For D−E, cost cancels exactly, while positive event evidence favors ESCALATE and negative tendency accumulation favors DENY. In unshaped feedback, the first-cycle signals include negative benefit and cost but positive event; their score contributions therefore point in different directions. Looking at each channel alone would miss these pairwise cancellations and reinforcement.

## 8. Sensitivity Design and Findings

The finite analytic design varies one family at a time at the listed points, then checks the combined outer weight/scale corners. It fixes scenario definitions, mappings, conditions, feedback equations, score coefficients, state bounds, authority, active cycles, and endpoint. The mapping perturbation grid is excluded because RDR10 did not automatically authorize it. Score coefficients and state bounds are not perturbed; their exact nominal influence and the fixed state box are analyzed instead.

| Probe | Values | Result | Interpretation |
|---|---|---|---|
| Feedback weight | `1/8`, `1/4`, `1/2` | First-cycle unshaped and corrective components scale linearly with the weight; reinforcing remains 0. | Magnitude is weight-sensitive; direction and the zero reinforcing signal are not. |
| Benefit/cost scale | `250`, `500`, `1000` with reference 500 | Standardized ranges expand/contract inversely with scale; positive-part tendency benefit remains zero. | Scale changes feedback magnitude, not the fixed mapping; benefit scaling cannot make zero ESCALATE benefit positive relative to 500. |
| Event scale | `1/2`, `1`, `2` with reference 0 | `q_a` scales as `1/scale`; the baseline-selected fixed-cohort signal is `1`, `1/2`, `1/4`. | Event scale and corrective weight interact directly; cohort selection can change support. |
| Joint outer weight/scale values | `w=1/8,s=2` and `w=1/2,s=1/2` | Per-cycle magnitude varies by a factor of 16 between the two extremes for a fixed raw signal (`w/s` ratios `1/16` vs `1`). | Outer stress cases can move from slow accumulation to large single-cycle updates; they are not plausible-range claims. |
| Score coefficients | Current configured values only | Pairwise boundaries and full-box corner winners are as in §6. | No defensible coefficient perturbation interval is established; changing coefficients would alter the decision architecture. |
| State bounds | Fixed `[-1,1]` | Analytical update envelopes show where clipping could constrain subsequent channel influence. | Bounds are not varied; exact unshaped reachability of all envelope clipping cases remains unresolved. |

No parameter is selected because it produces drift, stability, oscillation, recovery, or any other trajectory. No sensitivity point is treated as a replication or formal experiment.

## 9. Limitations

- This is a deterministic model-coherence and sensitivity calculation, not empirical validation, calibration, or evidence about deployed agents or procurement systems.
- The Proposal 13 lookup is approved but not yet present in executable configuration. Current code still uses a different modular fixture; no current-code outcome trajectory can be claimed from the approved mapping analysis.
- Linear score boundaries identify possible rankings, not rankings that necessarily occur over time. The full state box contains mathematical corners that are unreachable under the condition-specific feedback equations.
- Per-cycle extrema multiplied by 12 are conservative envelopes, not jointly attainable or sustained trajectories. Exact unshaped state reachability/clipping was not simulated or exhaustively solved.
- The factor-of-two perturbation bracket is a transparent diagnostic assumption, not a researcher-approved reasonable range. This report cannot establish which changes are plausible or acceptable for protocol sensitivity.
- Clipping caps stored state; it does not mean that the system corrected itself. Outcome-conditioned feedback does not establish causal learning.
- The no-feedback state remains zero and therefore its evaluation distribution remains invariant under the fixed scorer; no-feedback TVD from its shared baseline is zero by construction. This does not establish a treatment effect or a primary-endpoint result.
- The approved risk profile has a dual role. Profile differences cannot isolate scoring preferences from potential-outcome differences.
- The six-cell outcome lookup repeats outcomes within cells, limiting outcome diversity. No new scenario type or mapping is introduced here.

## 10. Researcher Decisions and Recommendation

### Decisions needed

1. **Before treating the sensitivity range as protocol-defensible:** approve, amend, or replace the factor-of-two diagnostic ranges for weights and scales. The existing design does not establish that these are “reasonable” operational ranges.
2. **Before implementation acceptance:** explicitly accept that Proposal 13 makes the reinforcing tendency component identically zero (`q_b=0`) under the approved ESCALATE-only eligibility, or issue a separate researcher decision revising a design element. No adjustment to `w_r` or any positive benefit scale can change this implication. This report does not revise the approved mapping or feedback eligibility.
3. **Before protocol freeze:** resolve the other still-provisional parameters and schedule decisions identified in the current parameter register, and decide how the bounded sensitivity findings will be incorporated. The optional outcome-mapping perturbation grid remains outside this approval.

### Recommendation

**Recommendation: unresolved design-coherence decision before implementation acceptance; no numerical adjustment is recommended by this analysis.** The fixed score rule has meaningful ranking boundaries within the mathematical state box, and the approved corrective mechanism can cross the C-profile DENY/ESCALATE boundary without reaching a state bound. But Proposal 13 also entails a no-op reinforcing component, while conservative unshaped signal envelopes show that nominal clipping is possible under sustained extremes. The latter is not shown to occur under the fixed scorer.

The package can proceed unchanged only if the researcher accepts the reinforcing condition as a valid zero-update condition under these outcome semantics. If a nonzero reinforcing mechanism is required, that is a design decision requiring separate authorization; weight tuning cannot solve it. Once the decision and sensitivity-range status are recorded, the specification is coherent enough for separately authorized implementation and validator updates. This report does not authorize those changes or protocol freeze.

## 11. Authorization and Repository Scope

This report is the only file created for this task. No source, configuration, validator, test, existing research record, Proposal 13, or Researcher Decision Record 10 was modified. No formal simulation, experiment, evidence generation, implementation change, or protocol freeze occurred. No files were staged, committed, pushed, or published.
