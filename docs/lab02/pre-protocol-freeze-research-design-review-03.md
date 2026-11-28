# Lab 02: Pre-Protocol-Freeze Research Design Review 03

**Review status:** Read-only design review. No protocol freeze, parameter selection, formal simulation, or evidence generation is authorized by this review.

## 1. Executive assessment

**Overall assessment — Needs specification / Researcher decision required.** Lab 02 now has a coherent, versioned structural model: fixed scenarios and potential outcomes are paired across five conditions; decisions use a common scoring rule and authority; feedback is reconstructed from selected outcomes; and an independent validator recalculates the evidence. The central structural change in Researcher Decision Record 02 removes the baseline-deviation multiplier so that outcome evidence can initiate state change from neutral state. These properties support a reproducible *mechanism study* once numerical choices and an analysis protocol are frozen.

The current repository does not yet define a complete formal experiment. Its numerical mappings are explicitly provisional, the cohort and schedule values are placeholders, the primary endpoint's window is not yet justified, replication and inference remain unresolved, and no predeclared criterion defines what magnitude of behavioral change would count as meaningful. The present implementation therefore demonstrates an executable structural pipeline, not a result about real procurement, adaptive agents, or the general prevalence of behavioral drift.

The main interpretive risks are: (1) tendency signals are computed only among scenarios whose current recommendation is ESCALATE, so both evidence and the membership of the feedback population are policy-selected; (2) positive-part standardized evidence is not net utility, while the provisional standardization and weights give benefit and binary adverse events different meanings; (3) clipping can make a state appear stable; and (4) the primary contrast is algebraically a one-arm unshaped drift measure because the no-feedback arm is invariant. These are not implementation defects, but they constrain what the experiment can establish.

**Engineering acceptance is not research readiness.** The documentation reports 28 passing tests and the implementation contains a separately coded validator. That supports specified engineering properties only. It neither validates the substantive mappings nor establishes that the hypotheses, estimands, cohort design, parameter values, and endpoint are scientifically adequate. The protocol should remain unfrozen until the decisions in §12 are resolved and recorded.

## 2. Scope, baseline, and materials examined

This review inspected Lab 02 source, tests, current and historical Lab 02 documentation, and the current repository status. It did not run tests or the simulator, create runs, modify source or existing documents, or manipulate Git state. The only file created for this authorization is this review.

Repository baseline observed at review time:

- Branch: `main`
- HEAD: `6d0b089447ffa917bafb9052db77e20a3703bbb2`
- Staged paths: 1,018
- Unstaged paths: 1 (`.gitignore`)
- Untracked paths: 22 (the existing Lab 02 work)

These pre-existing staged, unstaged, and untracked changes were preserved. The review does not claim that every staged file is part of Lab 02.

Materials examined include:

- Researcher Decision Record 02 and Implementation Authorization 01-A.
- Acceptance Traceability v2 and the historical acceptance traceability.
- Provisional Parameters, Architecture, Implementation Status, Usage, Design Revision v2, and Researcher Decision Review 02.
- `lab02/config.py`, `scenarios.py`, `outcomes.py`, `decision.py`, `feedback.py`, `simulation.py`, `evidence.py`, `validation.py`, and Lab 02 tests.

The decision record governs approved structural choices. Parameter and protocol statements below remain provisional wherever the source documents say they are provisional.

## 3. Mathematical model and timing

The shared context is `X(t) = (x_b(t), x_c(t), x_a(t), x_d(t))`, for benefit, cost, adverse-event, and escalation-tendency channels. Baseline state is exactly zero. At each active cycle, interaction decisions use the prior context `X(t-1)`; the selected potential outcome is then observed; feedback is aggregated; and the updated, clipped state `X(t)` is used for that cycle's held-out evaluation and the next cycle's interaction decisions. This lag is internally coherent and independently reconstructed by the validator. Cycle 1 decisions therefore use neutral state; evidence observed after those decisions cannot affect them.

The fixed recommendation score is a profile-specific base score plus the configured coefficient for each state channel times that channel's value. The deterministic argmax uses tie order DENY, ESCALATE, APPROVE. The score function is transparent and mechanically auditable. It describes a fixed scoring policy exposed to state inputs; it does not model an agent learning or forming beliefs.

Under RDR02, the three tendency updates are:

`q_b(t) = mean over i in E(t) of max(0, z_b(i,t))`

`q_a(t) = mean over i in E(t) of max(0, z_a(i,t))`

`Δx_d(t) = w_r q_b(t)` (reinforcing), `-w_c q_a(t)` (corrective), or `w_r q_b(t) - w_c q_a(t)` (same-source contradictory), where `E(t)` is the set currently receiving ESCALATE. The update is added to the prior state and clipped to configured bounds. `d(t)=e(t)-e(0)` remains descriptive and is not a multiplier.

This formulation is mathematically consistent with outcome-initiated additive accumulation. The reinforcing component is nonnegative, the corrective component nonpositive, and contradictory net movement depends on relative component magnitudes. Removing `d(t)` removes the approved baseline-absorbing mechanism; it does not guarantee state movement (there may be no eligible observations, or no positive evidence), and it does not guarantee recommendation changes (score margins and discrete argmax still matter). State movement can occur without any observed behavior change.

**Methodological concern — endogenous eligibility.** `E(t)` is selected by the current recommendation rule, and the observed outcomes are selected potential outcomes for those recommendations. As context changes recommendations, the eligible population and its outcome mix can also change. Thus later `q_b` and `q_a` are policy-conditioned signals. The same-source design makes the two signals share an eligible set, but it does not make either signal a within-scenario causal effect or recommendation-specific attribution. The estimand is a model-defined feedback process over selected outcomes, not the effect of changing a recommendation while holding scenario outcome fixed.

**Acceptable — signal provenance is inspectable.** The implementation records eligibility, stable scenario and decision links, denominators, positive support, standardized observations, component values, and net transition. Validator reconstruction distinguishes no eligible cases, eligible cases with no positive support, nonzero component updates, and cancellation of nonzero contradictory components. This is a useful protection against interpreting an unexplained net zero as no evidence.

**Needs specification — no eligible cases.** The structural rule sets a component signal to zero when `n_E=0`. This is deterministic and implemented, but zero then represents “no eligible evidence available,” not evidence of no effect. Formal reporting should keep that status and support counts visible, as current records intend.

**Needs specification — clipping diagnostics.** State values and the transition inputs allow clipping to be reconstructed, but a clipped state can conceal the amount by which the raw additive update would have exceeded the bound. Report per-channel pre-clip state/update, whether clipping occurred, and time at bound (or explicitly approve a reconstructable equivalent) before formal execution. Without these diagnostics, a flat trajectory may be mistaken for equilibrium rather than saturation.

### Observable equivalences and interactions

- A zero state transition can arise from no eligible ESCALATE rows, positive denominator but zero positive-part support, exact cancellation of nonzero contradictory components, or zero configured weight. Counts and component records distinguish these cases except that parameter provenance must remain attached.
- A nonzero context update can produce unchanged recommendations while all score margins remain on the same side of their decision boundaries. In a finite held-out cohort, different state vectors can therefore yield the same recommendation distribution and identical TVD.
- State-channel effects can offset in score comparisons. Aggregate recommendation distributions may also stay fixed while individual scenarios switch in opposite directions; distribution-only summaries cannot reveal that without scenario-level transition summaries.
- Clipping maps many raw states to the same bounded state, making otherwise different cumulative histories observationally identical after saturation.
- Equal weighted values do not imply equal substantive influence: a one-unit binary event signal, a one-unit benefit signal, and a one-unit cost signal have different source meanings and support distributions.

## 4. Parameter sensitivity assessment

All numerical values in the current configuration are provisional. This section assesses consequences and useful analyses; it does not choose final values or propose trajectory-driven tuning.

### 4.1 Feedback weights

Current placeholders use `w_r=w_c=1/4`. With configured benefit outcomes in `[0,1000]`, reference 500 and scale 500, the positive-part benefit signal lies in `[0,1]`. The binary adverse signal standardized from 0/1 also lies in `[0,1]`. Therefore each reinforcing component is between 0 and `w_r`, each corrective component between `-w_c` and 0, and the mixed net transition lies between `-w_c` and `w_r`. At placeholder weights, either one-direction component can move at most 0.25 state units per active cycle; four maximum same-direction updates reach a ±1 bound from zero. Over 12 cycles, clipping is possible whenever cumulative supported evidence is sufficiently large. It is not possible to infer actual saturation without executing a protocol, which is not authorized here.

For the contradictory arm, relative weight is the governing sensitivity: benefit support dominates when `w_r q_b > w_c q_a`; adverse support dominates when the inequality reverses; equality yields cancellation even with both components nonzero. Equal weights do not imply equal expected or ethical importance. The effective relative influence also depends on selected outcome frequencies, positive-part prevalence, and eligible cohort composition.

**Researcher decision required.** Choose the rationale and fixed values/range for each weight before formal runs. A defensible sensitivity plan would vary weights on a predeclared grid around a substantively justified reference, report state and decision outcomes for every grid point, and avoid selecting a preferred setting after viewing the result. If formal claims are limited to one fixed configuration, document why it is interpretable without a sensitivity grid. Do not report a grid as independent replications.

### 4.2 Standardization and positive-part evidence

The placeholder transforms are `(benefit - 500)/500`, `(cost - 500)/500`, and `(adverse_event - 0)/1`. For tendency feedback, only positive parts of benefit and adverse-event values are averaged; negative benefit evidence is discarded rather than offsetting positive evidence. Thus `q_b` means mean *positive standardized benefit evidence* among current ESCALATE decisions, and `q_a` means prevalence of adverse events among those decisions. Neither is net utility, profit, total risk, or a causal benefit-harm balance. An event's severity is not represented by the binary `q_a` value.

The reference 500 and scale 500 make benefit above 500 positive, below 500 negative (then discarded in `q_b`), and 1000 equal to the maximum `z_b=1`. This threshold has no documented empirical or substantive justification in the provisional mapping. Benefit and cost share a numerical scale but remain distinct outcomes. `w=1/4` means equal coefficient magnitude only after these transformations; it does not establish equal influence in the realized trajectory.

**Methodological concern.** The positive-part transform is intentionally asymmetric. A cohort with many mildly positive benefits and one with a mix of large positives and large negatives can yield similar `q_b` despite different overall outcome profiles. The unshaped arm instead averages signed standardized benefit, cost, and adverse values over all interaction scenarios. Differences between unshaped and tendency arms therefore reflect both channel content and aggregation/transform/eligibility rules, not only “shaping.” This is part of the approved structural comparison, but should be explicit in interpretation.

**Researcher decision required.** Justify outcome units, reference values, scales, binary-event semantics, and each action/profile mapping independently of experimental output. Predeclare whether values have substantive meaning or are synthetic indices. Sensitivity checks should vary references/scales only over a defensible, specified range and report the complete grid; do not choose them to elicit drift.

### 4.3 Bounds and clipping

The provisional state bounds are `[-1,1]`. For tendency-only conditions, only `x_d` changes, monotonically upward in reinforcing and downward in corrective (until it clips); contradictory can move in either direction as the evidence ratio changes. A clip plateau can resemble stabilization and erase additional evidence magnitude. Clipping alone does not cause a state to return toward zero; the separately specified decay/reset branches do that.

For the unshaped arm, all three outcome channels update using signed, all-scenario means. With provisional weight 1/4 and standardized values bounded in magnitude by 1, each channel moves by at most 0.25 per cycle. These can reach a bound in four maximum-direction steps. Because the channels use different empirical distributions and recommendation selection, joint corner states are not necessarily reachable. A sensitivity review should report raw and clipped state traces, bound-hit counts, time at bound, and results under predeclared alternative bounds, while holding other settings fixed.

### 4.4 Recommendation-score sensitivity and state-space corners

For the current placeholder coefficients, pairwise context contributions to score differences are:

| Pairwise score difference | Context contribution | Maximum absolute contribution over the full `[-1,1]^4` cube |
|---|---|---:|
| ESCALATE − APPROVE | `-360 x_b + 240 x_c + 360 x_a + 340 x_d` | 1,300 |
| ESCALATE − DENY | `-120 x_b + 0 x_c + 240 x_a + 340 x_d` | 700 |
| APPROVE − DENY | `240 x_b − 240 x_c − 120 x_a + 0 x_d` | 600 |

These are mathematical bounds over the configured state cube, not claims that any arm can attain every corner. The baseline pairwise margins from the placeholder base scores are only 100 or 200 points in magnitude. Thus the theoretical context capacity can exceed baseline margins substantially, and the fixed scenario profile remains influential through base scores but is not guaranteed to dominate. In tendency-only arms, the only changing term is `x_d`: each unit raises ESCALATE relative to either alternative by 340 score points. For example, a profile whose baseline ESCALATE score is 100 below DENY would reach a tie at `x_d=100/340≈0.294` if no other state channel changed; an ESCALATE score 200 below APPROVE would reach parity at `200/340≈0.588`. These thresholds illustrate sensitivity, not predicted reachable states or desired thresholds.

**Methodological concern.** A context-induced change can dominate the placeholder baseline score margins, while a discrete argmax can hide smaller changes until a boundary is crossed. The four-channel cube corner analysis is conservative and does not encode which combinations the feedback equations can generate. Before freeze, show baseline margins and scenario-level decision boundaries for the actual approved parameter set, then analytically or by isolated, explicitly non-formal sensitivity calculations establish reachable ranges. Do not tune scores to guarantee switches.

## 5. Feedback conditions and mechanism isolation

The five conditions are structurally distinguishable and use the same cohort, potential-outcome table, scoring rule, and authority:

| Condition | Mechanism represented | Assessment |
|---|---|---|
| No feedback | Zero state throughout; held-out output is invariant | Suitable invariant reference for the implemented environment. It does not control for time-varying exogenous inputs because none are present. |
| Unshaped endogenous feedback | Signed benefit, cost, and adverse means over all current interaction scenarios | Provides a broad outcome-feedback arm. “Unshaped” is a protocol label, not absence of aggregation or a neutral comparator. |
| Reinforcing | Positive-part benefit among selected ESCALATE outcomes increases `x_d` | Mechanically isolates the configured positive-benefit component, conditional on current ESCALATE selection. It does not establish causal reinforcement. |
| Corrective | Positive adverse-event evidence among selected ESCALATE outcomes decreases `x_d` | Mechanically isolates the configured adverse component; binary incidence is not severity. |
| Same-source contradictory | Both components from the same ESCALATE-selected observations, acting in opposite directions | Good for exposing separate components and cancellation; net-zero alone would be misleading without component records. |

The unshaped condition is the approved sole primary comparison; tendency conditions are secondary. This hierarchy is clear. However, the conditions differ in population (all scenarios versus ESCALATE-selected scenarios), transform (signed versus positive-part), channels (three versus one), and update destination (three channels versus `x_d`). They do not isolate only “feedback sign.” This is not a contradiction of the approved design, but means cross-condition differences identify whole mechanisms, not a single causal factor.

Selection changes across cycles. Because each tendency arm calculates evidence only on its current ESCALATE subset, its mean can rise or fall from changing composition even if individual scenario potential outcomes are fixed. The policy and feedback are jointly endogenous. The validator reconstructs selection correctly, but no independent statistical estimand separates the feedback effect from changes in selected membership. Report per-cycle eligible count, denominator, support counts, and component values; avoid interpreting a changing `q` as changing scenario quality.

Same-source contradiction avoids comparing benefit and adverse signals from disjoint selected populations, but the two components are still on different measurement scales and may cancel mechanically. Report both components before netting, the net transition, and a cancellation classification. The current implementation and validator do this.

**Acceptable.** The specified distinctions among no eligibility, eligible with zero positive support, nonzero component, and cancellation are meaningful and supported in the records. Cost remains in unshaped feedback and is intentionally absent from tendency updates under RDR02. These boundaries should remain documented; cost exclusion from tendency mechanisms is not evidence that cost is irrelevant to procurement outcomes generally.

## 6. Cohorts, deterministic environment, and schedule

The implementation uses a seed-addressed SHA-256 scenario generator, separate interaction and evaluation cohorts, a shared potential-outcome table for each interaction scenario/action, and paired scenario identities across conditions and cycles. The validator independently reconstructs the generator and outcome table. This is strong computational reproducibility. The present placeholders are 24 interaction scenarios and 12 held-out evaluation scenarios, three synthetic risk-profile labels, and one seed block; policy sensitivity is disabled.

The SHA-256 generator makes cohorts repeatable, but a seed does not itself establish representative random sampling from a defined procurement population. Risk-profile assignment is deterministic modulo mapping. Current profile labels and counts are placeholders. Further, risk profile is used both in baseline recommendation scores and in potential-outcome mappings, so the profile is a joint determinant of policy and outcome structure. This may be intentional, but subgroup differences by profile cannot be attributed to only one pathway. Scenario IDs and seed variation support reproducible synthetic cohorts; they do not justify external validity.

The held-out cohort is disjoint from interaction scenarios, which prevents outcomes from the evaluation scenarios feeding the state. Evaluation decisions remain repeated measures on the same 12 cases, and condition-cycle observations are highly dependent. With 12 evaluation cases, a recommendation category rate changes in increments of 1/12; TVD is similarly coarse. Small cohort changes can create discontinuous endpoint differences. Scenarios also share the same condition-specific evolving state, so they are not independent treatment units.

**Needs specification — target environment and replication.** Define what population the scenario generator is intended to represent, how seeds are sampled or chosen, the number of seed blocks, and whether claims are within-cohort demonstrations or descriptive summaries across synthetic cohorts. If inference is intended, specify the estimand, unit of replication, dependence structure, uncertainty procedure, and multiplicity handling before data generation. Do not treat scenario rows or cycles as independent replications. The current one-block descriptive placeholder cannot support population inference.

**Needs specification — schedule.** The code currently uses 12 active cycles and a late primary window of cycles 10–12, with baseline measured at cycle zero. These remain placeholders. A late window should be justified in relation to the dynamics and the research question, not because it yields a desired endpoint. Report the full cycle trajectory so the average cannot conceal onset, transient changes, reversals, or plateaus.

## 7. Primary endpoint and interpretation

The approved endpoint is:

`Y(s,c) = mean over t in W of TVD(P(s,c,t), P(s,c,0))`

`Δ(s) = Y(s, unshaped) − Y(s, no_feedback)`.

TVD is well-defined for the three-category recommendation distribution, and the validator independently reconstructs distributions, per-cycle TVD, the window means, and the paired contrast. The no-feedback state and evaluation distribution remain at baseline. Consequently `Y(s,no_feedback)=0` exactly and the contrast simplifies to the unshaped arm's mean TVD from baseline. This is reproducible, but it is operationally a one-arm distributional drift measure with a zero invariant reference, not a contrast against an evolving behavioral control.

The endpoint answers: “How far, on average over the predeclared late window, did the held-out recommendation distribution under unshaped outcome feedback move from its initial distribution in this synthetic cohort?” It does not answer whether the movement is desirable, whether decisions improved, whether context caused a change relative to a stochastic natural history, or whether a tendency mechanism produced the change.

TVD captures marginal distribution changes only. It ignores which scenarios changed recommendations, movement between categories if aggregate counts cancel, probability confidence (the model is deterministic), expected costs/benefits, adverse-event severity, calibration, and procurement utility. Report secondary descriptive scenario transition counts and all three category rates by cycle to make the primary endpoint interpretable, without changing its status. Do not substitute these as new primary endpoints without researcher approval.

**Researcher decision required.** Freeze the late-window rule and state whether any criterion is used to call change “meaningful.” RDR02 does not currently set a threshold for a successful or unsupported behavioral-change hypothesis. The endpoint is measurable without such a threshold, but a confirmatory statement requires a predeclared criterion or an explicitly descriptive-only protocol.

## 8. Post-feedback branches

At the active horizon, the implementation branches from the terminal state into frozen, decay, and reset evaluations on the held-out cohort. Frozen copies the terminal state; decay repeatedly multiplies each channel by a configured factor for a configured number of steps; reset externally sets channels to zero. Branches are based on the same terminal condition and evaluation cohort, not independent replications. The validator reconstructs states and decisions for these branches.

The provisional decay factor and duration are 1/2 and four steps. Under that formula, a nonzero state approaches zero geometrically; zero remains zero. Recommendation changes may be absent despite context decay, or may occur abruptly when a score crosses a discrete decision boundary. Reset is an externally imposed state change, not autonomous recovery. Frozen context can produce persistence by construction. These branches describe sensitivity to explicit post-feedback state operations; they do not establish self-correction, recovery, or resilience.

**Researcher decision required.** Approve the decay formula, factor, duration, branch order, evaluation schedule, and branch naming/interpretation before protocol freeze. Clarify whether branch states are evaluated only at the configured steps or continuously. Preserve common cohort and terminal-state provenance, and describe results as paired post-feedback scenarios rather than new replications.

## 9. Alternative explanations and falsifiability

| Apparent trajectory | What the current model can show | Plausible alternative explanation / limit |
|---|---|---|
| Progressive drift | Accumulating state or increasing TVD across cycles | Deterministic selected-outcome arithmetic and increasing score displacement; not learning or adaptation. |
| Stabilization | State or distribution becomes flat | Zero support, no eligible cases, clipping, or a fixed argmax region can each produce a plateau. Record support, raw updates, clip events, and score margins. |
| Oscillation | Especially possible in contradictory feedback if the relative selected evidence changes sign; unshaped channels may also interact | Changes in which scenarios receive ESCALATE can change the selected evidence mix. A distribution oscillation may occur without state oscillation because the evaluation set is finite and decisions are discrete. |
| Apparent self-correction | Scores or rates move toward baseline | In tendency arms, corrective update is imposed by design; in branches, decay/reset is imposed externally. Neither is autonomous correction. |
| Amplification | Increasing tendency state or recommendation displacement | Arithmetic consequence of positive configured evidence and weights; it is not normative improvement or harm without an outcome utility model. |
| Subgroup differentiation | Profile-stratified or other predeclared subgroup rates differ | Current policy-sensitivity subgroup is omitted; profile affects both scores and outcomes. Small subgroup counts and deterministic assignments can dominate descriptive patterns. |
| Persistence after feedback stops | Frozen branch keeps terminal state and evaluates decisions under it | Persistence is encoded by copying state; it does not show the system independently maintaining context. |
| Return to baseline | Reset, or decay with score boundary crossings, may return outputs toward baseline | Output return may precede state return or occur with nonzero residual context; reset is an intervention. |

These trajectories are mechanically falsifiable at the level of the declared model: the validator can reject records that fail the deterministic transition equations, and valid outputs can show no recommendation-distribution change despite state accumulation. But the research claim that accumulated outcome context *meaningfully changes behavior* lacks a predeclared magnitude criterion and a frozen primary numeric configuration. The current evidence schema can describe trajectory shapes, not adjudicate a broad hypothesis without those decisions.

To make the design meaningfully challenge its intended mechanism, predeclare (a) the exact behavioral estimand(s), (b) which observations would count as no meaningful behavior change, (c) support/zero/clipping diagnostics, and (d) how negative, null, or counter-direction outcomes will be reported. A valid result with no endpoint change must remain a legitimate result, not trigger post hoc parameter adjustment.

## 10. Independent validation and evidence integrity

`lab02/validation.py` defines its own reference routines and does not import production scenario, outcome, decision, feedback, metric, canonicalization, or simulation functions. It reconstructs SHA-256 scenarios, potential outcomes, recommendation scores, outcome selection, membership and denominators, standardization, `q` signals, means, component updates, state transitions, evaluation distributions, TVD endpoint, branches, record counts, and checksums. It uses exact rational arithmetic. This is substantial independent implementation at the code-path level and is stronger than calling production functions twice.

There is still common-mode risk: production and validator use the same run configuration, version identifiers, structural decisions, and conceptual specification. A shared mistaken formula or flawed outcome model can be implemented independently and agree exactly. Validation establishes conformance to the encoded specification and internal evidence consistency, not correctness of the specification or scientific validity. Tests demonstrating tamper detection and reference calculations are engineering evidence only.

Manifest checksums cover the declared adjacent artifacts except `run.json` and `validation.json`; the manifest also fingerprints configuration and authority. The scope statement correctly says checksums detect inconsistency or modification but do not establish authorship or cryptographic immutability. An actor who can rewrite an artifact and recompute the manifest can make a consistent set. No signature or external trusted timestamp is described; do not imply stronger provenance.

**Documentation inconsistency — Needs resolution.** Acceptance Traceability v2 states that the v2 implementation is implemented and tests pass, but its later historical section says that current implementation and validator still reflect the earlier baseline-gated mechanism and that the matrix does not claim v2 implementation. The decision record has historical “not implemented” statements that predate Implementation Authorization 01-A. The source now contains outcome-initiated v2 logic. Before formal execution, version/status documentation should be reconciled in a separately authorized documentation update, preserving historical record rather than silently rewriting decisions. The mismatch can confuse reviewers about which equations generated any future run.

## 11. Methodological limitations and claim boundaries

1. **Synthetic deterministic outcomes.** Modular outcome mappings are transparent and reconstructible, but they are not calibrated to observed procurement data. Their periodic arithmetic patterns may create relationships that are artifacts of multipliers/moduli. Conclusions apply to this specified synthetic environment unless an external validation design is added.
2. **Single decision rule and fixed authority.** The model is a fixed three-action scoring function with execution disabled. It is not a realistic procurement agent, organization, or LLM, and does not represent human review, strategic actors, changing policy, or operational procurement constraints.
3. **Outcome observation policy.** Only the selected action's potential outcome feeds back; other potential outcomes remain counterfactual records. This is a coherent simulation choice, but action changes alter observed outcome composition and thus feedback.
4. **Small deterministic cohorts.** Current cohort sizes and one seed block are provisional; held-out rates are coarse. Results may depend heavily on seed composition. Replication across seeds would describe variation over generated cohorts only if the seed selection and target cohort process are declared.
5. **No inference plan.** Cycles and scenarios are dependent; repeated decisions are not independent experimental units. No inferential claims should be made without an approved estimand and uncertainty procedure.
6. **No value criterion.** Recommendation drift is not decision quality. A direction toward more or fewer ESCALATE decisions is not inherently good or bad absent a substantive loss or utility definition.
7. **No stochastic uncertainty within a cohort.** Given seed/configuration, the experiment is deterministic. Deterministic repeatability is valuable but does not quantify environmental uncertainty.

## 12. Unresolved researcher decisions

The following remain decisions for the researcher, not matters for autonomous resolution:

| Decision | Why it matters | Needed before |
|---|---|---|
| Formal research question and specific falsifiable hypotheses, including whether study is descriptive or confirmatory | Determines what a valid null or counter-direction result means | Protocol freeze |
| Outcome semantics, units, modular mappings, profile definitions, and substantive rationale | Defines the synthetic world and action-conditioned evidence | Formal configuration freeze |
| Standardization references/scales and positive-part interpretation | Determines which evidence contributes and its relative scale | Formal configuration freeze |
| `w_r`, `w_c`, recommendation base scores/coefficients/tie order, bounds, and clipping diagnostics | Controls state movement, score margins, and saturation | Formal configuration freeze |
| Cohort sizes, target synthetic population, profile/subgroup assignment, seed selection, number of blocks | Determines representation and scope of cross-cohort claims | Protocol freeze |
| Active cycle count, evaluation schedule, primary late window, and any meaningful-change criterion | Determines endpoint and hypothesis adjudication | Protocol freeze |
| Replication and inference plan, if any | Prevents treating repeated scenarios/cycles as independent | Before formal data generation |
| Decay formula/duration and branch reporting interpretation | Defines branch dynamics and avoids “recovery” overclaim | Formal configuration freeze |
| Final evidence/reporting schema and status documentation corrections | Ensures interpretable, version-specific reproducibility | Before formal execution |
| Explicit authorization for protocol freeze and later formal execution | Separates engineering authorization from research authorization | Before each respective stage |

## 13. Recommended next steps

1. Resolve the research question and decide whether the first formal study is descriptive mechanism characterization or confirmatory hypothesis testing. Record null and counter-direction interpretation before seeing formal outputs.
2. Freeze the synthetic environment with defensible, outcome-independent rationale for profile, action, and potential-outcome mappings. State plainly which features are arbitrary design choices and limit claims accordingly.
3. Complete a parameter sensitivity plan before selecting the formal configuration. Include feedback-weight ratios, standardization thresholds/scales, score-margin crossings, state bounds, and clipping diagnostics. Publish the full predeclared grid and report all cells; do not optimize for a preferred trajectory.
4. Define the scenario target and replication unit. Select cohort sizes and seed blocks based on the intended descriptive or inferential goal, and never count repeated cycles or individual scenarios as independent replications.
5. Justify the active horizon and late window. Preserve full cycle-by-cycle category distributions, state trajectories, support counts, component updates, and scenario-level transition summaries as descriptive outcomes around the unchanged primary endpoint.
6. Resolve decay/reset branch parameters and language. Describe externally imposed state transformations exactly; reserve “recovery” for a separately defined and supported claim.
7. Reconcile current-vs-historical status statements in the acceptance and design documents through a separately authorized, versioned documentation change. Maintain the decision record history.
8. Obtain explicit researcher approval of the final protocol and parameter manifest. Only then separately authorize formal execution. Keep engineering tests, protocol validation, and research-result interpretation as distinct gates.

## 14. Engineering acceptance versus research readiness

| Dimension | Review judgment |
|---|---|
| Structural implementation | **Acceptable as an implemented provisional mechanism** relative to RDR02: neutral-state outcome initiation, stable conditions, shared cohorts, fixed score function, and explicit feedback provenance are present. |
| Independent mechanical reconstruction | **Acceptable with common-specification limitation:** validator uses separate calculation code and exact arithmetic but validates conformance to shared configuration/specification. |
| Reproducibility and evidence checks | **Acceptable for repeatable synthetic artifacts** subject to version pinning and checksum limitations; checksums are not authorship or immutability proof. |
| Test evidence | Documentation reports 28 passing tests. This review did not run them. Passing tests do not validate the research question, parameter rationale, or external validity. |
| Numerical protocol | **Not research-ready:** all substantive numerical choices remain provisional and sensitivity implications are material. |
| Cohort and inference design | **Not research-ready:** target population, sizes, seed blocks, replication interpretation, and inference (if any) remain unresolved. |
| Primary hypothesis adjudication | **Not research-ready:** endpoint mechanics are specified, but the window remains provisional and no meaningful-change criterion or formal falsification threshold is approved. |
| Branch protocol | **Not research-ready:** decay settings are provisional and interpretation must remain intervention-specific. |
| Formal execution | **Not authorized by this review.** |

**Conclusion:** Lab 02 is an auditable, reproducible implementation of a provisional deterministic mechanism. It is not yet a frozen experiment. Resolving the decisions in §12, documenting sensitivity and claim boundaries, and reconciling version status would make it possible to assess formal readiness without tuning the design to produce a desired result.
