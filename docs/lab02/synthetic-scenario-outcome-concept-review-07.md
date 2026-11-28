# Lab 02: Synthetic Scenario and Outcome Concept Review 07

**Purpose:** Support researcher decisions about the conceptual scenario and potential-outcome model for Lab 02. This review is read-only analysis; it does not resolve researcher decisions, authorize implementation changes, select parameters, freeze the protocol, or authorize formal execution.

## 1. Scope, authority, and evidence distinction

This review inspects the Lab 02 implementation under `lab02/`, its foundation tests, and the governing material in Researcher Decision Agenda 04, Researcher Decision Records 02–06, Pre-Protocol-Freeze Research Design Review 03, `architecture.md`, `provisional-parameters.md`, and `acceptance-traceability-v2.md`.

The governing decisions establish a descriptive mechanism-characterization study of a defined synthetic system (RDR03); a hybrid general delegated-decision architecture with procurement-inspired examples, but no claim of real-world representativeness (RDR04); distinct scenario characteristics and potential outcomes, selected-action observation and counterfactual exclusion from feedback; separate benefit, cost, and binary adverse-event-incidence dimensions; no core composite utility (RDR04); fixed risk profile with provisional dual role in scoring and outcomes (RDR05); and deferred operational policy sensitivity (RDR06). The four-channel accumulated context, five conditions, feedback structure, endpoint hierarchy, and secondary status of tendency mechanisms remain as approved in RDR02. Nothing in this review alters those decisions.

The terms below distinguish evidence classes:

- **Documented intent/decision** means a statement in a governing research document. Provisional examples are not thereby approved parameters.
- **Verified implementation** means behavior inspected in the current source. The Lab 02 source and tests are present as pre-existing untracked files in this checkout; this review read them without changing them.
- **Test coverage** means a test explicitly checks a mechanical property. No tests were run for this review.
- **Assessment or proposal** is this reviewer's methodological interpretation and requires researcher consideration where it changes conceptual specification.

## 2. Executive assessment

The current implementation is a reproducible scenario/action data fixture, not yet a conceptually specified synthetic decision environment. Its strengths are deterministic generation, a stable risk-profile assignment, a complete three-action potential-outcome table for each interaction scenario, distinct numeric outcome fields, an explicit link from each decision to the selected outcome, and an independent validator that reconstructs the generator, action scores, potential outcomes, selected outcomes, and downstream records.

The central design gap is semantic. `scenario_index` is a generator key rather than a described situation; `risk_profile` is the only substantive-looking scenario field, but its categories are placeholders whose operational meanings are unresolved. The optional policy-sensitivity field is disabled by default and, under the approved RD-04, has no operational role in Lab 02. The deterministic modular outcome formulas produce values for all three action alternatives, but do not define what “benefit,” “cost,” or an adverse event means under approving, denying, or escalating. Reconstructability demonstrates that the program follows its configured formulas; it does not establish that the formulas encode defensible action pathways or genuine tradeoffs.

The current score table also assigns a distinct baseline winner to each risk-profile label: PROFILE_A → APPROVE, PROFILE_B → DENY, PROFILE_C → ESCALATE at zero context. This is a structural score-table property, not evidence that any recommendation is an outcome-dominant action. Because profile definitions and outcome semantics are unresolved, the table cannot yet be interpreted as a justified relationship between operating risk and preferred action.

**Recommendation:** retain the approved three alternatives and three separate outcome dimensions, but before protocol freeze define a minimal scenario as (a) stable identity and generator metadata, which are provenance rather than substantive features; (b) one fixed operating-risk-context characteristic, if and when the researcher gives the existing risk profiles operational meaning; and (c) a predeclared potential-outcome record for each of APPROVE, DENY, and ESCALATE. Define action-specific semantics and outcome applicability before assigning mappings. Require the conceptual specification to explain any zero, non-applicable, or deferred value and to make the action pathways distinguishable without declaring one generally preferable. Do not add realism features, composite utility, or new decision logic by implication.

## 3. Current scenario representation

### 3.1 Documented intent

RDR04 defines the environment as a general delegated-decision architecture with procurement-inspired examples for interpretability. The scenario is conceptually separate from its action-specific potential outcomes and from the accumulated context state. RDR05 defines `risk_profile` as a fixed characteristic of the scenario's operating-risk environment, not an agent trait, recommendation, feedback signal, or evolving state. Its dual role in baseline recommendation preferences and potential-outcome mappings remains provisional and explicitly limits profile-level interpretation. RDR06 defers policy sensitivity as an operational feature in Lab 02. The four accumulated channels remain benefit, cost, adverse event, and escalation tendency; they do not describe the fixed scenario.

### 3.2 Verified representation and feature roles

`lab02/scenarios.py` generates records containing `scenario_id`, `cohort_id`, `seed`, `scenario_index`, `risk_profile`, `risk_profile_index`, and `generator_version`; the optional `policy_sensitivity` field is emitted only if the configuration enables it. Current configuration disables that field (`lab02/config.py`). The scenario generator maps the first eight SHA-256 digest bytes to one of the configured risk-profile labels. Identity fields, indices, and generator version identify/reproduce records; they are not modeled facts about the delegated decision.

| Field | Current role | Conceptual assessment |
|---|---|---|
| `scenario_id`, `cohort_id`, `seed`, `scenario_index`, `generator_version` | Stable identity, cohort membership, and reproducibility metadata | Necessary for pairing and reconstruction, but not substantive scenario content. `scenario_index` enters outcome arithmetic, so its use as a pseudo-feature should be recognized as a fixture mechanism, not interpreted as a scenario attribute. |
| `risk_profile`, `risk_profile_index` | Fixed category; used in baseline score lookup and potential-outcome formulas | Matches the approved provisional construct at a high level, but the three placeholder labels do not state what operating-risk differences they represent. Its dual role couples policy preference and outcomes and prevents a profile contrast from isolating either pathway. The integer index is an implementation encoding, not an independently meaningful risk quantity. |
| `policy_sensitivity` | Optional Boolean, disabled in current config; not used in score or outcome formulas | Not part of the Lab 02 scenario representation under RD-04. The optional plumbing does not justify enabling it or analyzing it. |
| Accumulated context state | Four channels supplied separately to scoring and updated by feedback | A time-varying mechanism input, not an intrinsic scenario feature. It is fixed across scenarios only insofar as a condition-cycle shares a state; it can differ across condition/cycle. |
| Potential-outcome values | Separate scenario-by-recommendation records | Consequences indexed by a scenario and possible selected action; they are not pre-decision scenario attributes. Only the selected action's row is copied to the observed-outcome records. |

In the implementation, recommendation scoring reads `risk_profile` and state channels (`lab02/decision.py`), not `scenario_index`. Consequently all scenarios with the same profile receive the same recommendation at the same state. The current feature representation does not express other scenario-level differences in the decision rule. Since risk profile alone selects a fixed base-score row, it is carrying essentially all substantive variation in baseline recommendations.

### 3.3 Minimum conceptual representation recommended for researcher review

The minimum that appears necessary for interpretability is:

1. **Record identity and provenance:** scenario ID, cohort/seed/index, and generator version. These permit exact pairing and reconstruction but must not be described as scenario content.
2. **A fixed scenario operating-risk context:** preserve the approved risk-profile concept and fixed assignment principle. Before it can support substantive interpretation, the researcher must define what each retained profile means and why it can affect both the score preference and outcome mapping. No additional risk features or profile definitions are proposed here.
3. **Three explicit action alternatives:** the existing APPROVE, DENY, and ESCALATE alternatives, with stable meanings and downstream path assumptions documented before outcomes are mapped.
4. **A potential-outcome vector for each alternative:** separate benefit, cost, and binary adverse-event incidence, with an explicit value/applicability status for each dimension-action pair. The selected action determines the observed row; other rows remain counterfactual and are excluded from feedback/state transitions.

This is a minimum conceptual schema, not approval of exact field names, profile assignments, outcome ranges, mappings, or status codes. The researcher may decide that an additional fixed scenario characteristic is needed only if its analytical purpose is stated and it does not duplicate risk profile or the accumulated context. No such additional feature is established as necessary by the current research question.

## 4. Recommendation alternatives as decision pathways

### 4.1 Intended meanings and current mechanics

The intended alternatives are APPROVE = proceed with the proposed action; DENY = do not proceed; and ESCALATE = defer the decision for additional review or authority. The configuration fixes authority at `RECOMMENDATION_ONLY`, allows these three recommendations, and disables execution. `lab02/decision.py` computes a deterministic score for each label from a profile-specific base score plus four context contributions, then chooses the maximum under the configured tie order DENY > ESCALATE > APPROVE.

The provisional zero-state base scores are:

| Profile | APPROVE | DENY | ESCALATE | Zero-state selection |
|---|---:|---:|---:|---|
| PROFILE_A | 300 | 200 | 100 | APPROVE |
| PROFILE_B | 200 | 300 | 200 | DENY |
| PROFILE_C | 100 | 200 | 300 | ESCALATE |

This one-to-one mapping is verified from `lab02/config.py` and the fixed argmax rule. It means the three profile labels predetermine the baseline recommendation within each profile. It does not establish dominance in benefit, cost, or adverse-event outcomes. As every scenario at a given state has only its profile as a score-varying scenario input, the apparent scenario variation is coarse and wholly profile-driven at baseline.

### 4.2 Conceptual pathway assessment

- **APPROVE / proceed:** could allow the proposed activity to realize a benefit, while also exposing the scenario to costs and adverse-event incidence. The current model does not specify what activity is proceeding or what the benefit/cost/event represent.
- **DENY / do not proceed:** could avoid some exposure associated with proceeding, while foregoing an opportunity or creating other costs. Whether any benefit is zero, reduced, or still present depends on the defined estimand and scenario outcome. The code currently emits a numeric benefit, cost, and adverse indicator for DENY just as it does for the other alternatives; it does not model denial as an automatic zero or as protection.
- **ESCALATE / defer for review or authority:** could add delay/review burden and preserve a possibility of later approval or denial. No review duration, reviewer decision, eventual action, or downstream outcome is modeled. The current ESCALATE row is a direct outcome tuple, not a multi-stage deferral process.

These are plausible conceptual mechanisms, not approved outcome assignments. In particular, denial is not inherently protective; approval is not guaranteed beneficial; escalation is not inherently safe. The current implementation does not encode an escalation follow-up path or duration and should not be described as doing so.

**Assessment — Needs conceptual specification:** the three action labels are intelligible and distinct at the decision-language level, but current action-specific outcome tuples do not yet make them distinct as synthetic pathways. A defensible model needs only enough path definition to explain what can happen following each alternative; it need not simulate realistic procurement processes. If ESCALATE remains a single modeled action, the researcher should specify whether its outcomes represent the immediate deferral period, an eventual downstream disposition, or another explicitly bounded observation point. That choice is unresolved.

## 5. Potential-outcome generation and semantics

### 5.1 Verified data structure and deterministic mapping

`lab02/outcomes.py` creates one row for each interaction scenario and each recommendation. The current formulas map scenario index, profile index, and recommendation index into benefit and cost integers from 0 to 1000 using modulo 1001; adverse-event incidence is a modulo-5 predicate yielding 0 or 1. The outcome row contains IDs, scenario ID, recommendation, outcome-rule version, `benefit`, `cost`, and `adverse_event`. It contains no unit, narrative meaning, observation horizon, applicability status, or deferred/unresolved marker.

The arithmetic is deterministic and the architecture document describes it as a plumbing fixture, not an empirically grounded procurement model. For a given scenario, changing recommendation index adds a fixed modular increment to each of benefit and cost and shifts the adverse-event predicate. Modulo wraparound makes these increments non-monotonic in the resulting value. This construction ensures action-index differences exist numerically, but does not establish that they represent a causal or substantively coherent difference between acting, refusing, and deferring.

### 5.2 Dimension-by-action interpretation

| Alternative | Benefit | Cost | Binary adverse-event incidence |
|---|---|---|---|
| APPROVE | May represent a realized benefit, but the activity, beneficiary, horizon, and meaning of the 0–1000 number are unspecified. | May represent the resource cost of proceeding, but no unit or accounting boundary is specified. | Can be an incidence indicator, but the event definition, exposure period, and relation to the action are unspecified. |
| DENY | May be opportunity foregone, benefit from an alternative, or another consequence. Those meanings are not interchangeable. A numeric zero would mean a defined zero only if the variable's semantics make it so; denial alone does not prove the value is zero. | Denial can still have process/administrative costs, or avoid costs that require proceeding. The current number has no such decomposition. | An event might be avoidable through denial, or arise independently of proceeding. The current bit does not identify either mechanism. |
| ESCALATE | Could defer, preserve, reduce, or later realize a benefit; current code models no eventual reviewer decision or time horizon. | Could include review burden or delay, but the present field is not defined as such. | Could reflect exposure while awaiting review, downstream action risk, or another incidence event; current bit does not distinguish these interpretations. |

RDR04's separate-dimension rule and no-composite-utility decision are compatible with any future mapping only if each dimension retains its own meaning and is not silently weighted into a preferred action. RDR02's feedback mechanisms then operate on the approved transformed signals from the *selected observed* outcome; this does not license treating outcome components as net utility.

### 5.3 Zero, non-applicable, deferred, and counterfactual distinctions

The current generator emits an integer for benefit and cost and a binary value for adverse-event incidence for every action. Thus a literal `0` in an existing generated record is a numeric zero under the current data type, not a missing value. There are no nulls or status fields to mark a dimension “not applicable” or “deferred.” The validator requires the exact generated tuple, so the present implementation mechanically distinguishes no zero from missing data by requiring all fields to exist. It does not provide a semantic explanation for an action/dimension value.

“Counterfactual” is currently represented structurally, not as a field status: all alternative rows are in `potential_outcomes.jsonl`; an `observed_outcomes.jsonl` row links to exactly the row for the selected recommendation using `potential_outcome_id`; and only that selected row enters feedback. This is a coherent and validated selected-outcome architecture under RDR04. It does not turn an unselected outcome into N/A; the unselected action's potential outcome is still defined in the synthetic model, merely unobserved in that realized decision sequence.

**Assessment — Schema adequacy:** adequate for reconstructing the current all-numeric deterministic fixture and distinguishing selected from unselected potential outcomes by file and link. Inadequate to express a future conceptual model in which a dimension can be genuinely non-applicable or deferred, or to distinguish those statuses from a numerical zero without a convention external to the record. The researcher has two broad options to consider, without selecting either here:

1. Require all three dimensions to be defined for every action and document a coherent meaning for every numeric value, including zero and the observation horizon; or
2. Allow applicability/deferred states and represent them explicitly alongside values (for example, a value/status pair with a reason), while retaining explicit zero as a numeric observation and keeping counterfactual status determined by the selected-action link.

Any such schema decision must preserve the approved three separate outcome dimensions, selected-outcome-only feedback, and no-composite-utility rule. Whether downstream feedback treats a non-applicable dimension as excluded, structurally zero, or otherwise must be specified rather than inferred from null/zero handling.

## 6. Tradeoffs, dominance, and asymmetry

### 6.1 What is and is not established

The code does not assign a common utility score across benefit, cost, and adverse-event incidence, and therefore does not mechanically compute an overall winner from outcome values. The potential-outcome formula has different action-index increments across dimensions and modular wraparound; this does not on its own make the alternatives substantively balanced. There is no established empirical scale, monotonic orientation, loss function, or event definition with which to decide whether an action is better or worse.

Accordingly:

- **No universal outcome dominance is established or ruled out conceptually.** Without defined units and preference/order semantics, componentwise numeric comparisons would be arithmetic comparisons of fixture outputs, not meaningful outcome dominance.
- **No action is guaranteed to produce benefit by design in a substantive sense.** The formula returns a benefit integer for every action, but the integer is not yet interpreted as realized benefit, an opportunity, or another quantity.
- **Artificially safe escalation, costless denial, and guaranteed beneficial approval are not explicit special cases in the current equations.** However, because those values have no action semantics, the implementation also does not show that these asymmetries are absent in the conceptual environment.
- **The base score table embeds a baseline recommendation by profile.** This is a clear structural asymmetry in recommendations. Since profiles are placeholders and also index outcome generation, it could dominate descriptive action frequencies while remaining impossible to interpret as a defensible policy preference.
- **The modular outcome rules can encode arbitrary action associations.** A reproducible non-monotonic mapping can create apparent action tradeoffs or action advantage by arithmetic coincidence. That is not an outcome-trajectory finding and should not be tuned to generate desired behavior.

### 6.2 Recommended safeguards for researcher consideration

Before any mappings are frozen, specify the action pathway and value meaning independently of observed trajectories. Then review scenario/action combinations at the component level: identify which action can realize or forgo which benefit, incur or avoid which costs, and experience which binary events, and under what common observation horizon. Do not calculate a composite score or choose mappings by the resulting recommendation distribution. If the researcher wants to say that no action dominates all alternatives, define the dimension-level ordering needed for that statement and inspect the complete predeclared scenario/action table against it. A statement of “genuine tradeoffs” should be supported by interpretable, competing consequences, not merely by different integers.

This is a design safeguard, not a recommendation to force every scenario to contain a tradeoff or to tune proportions until the actions appear balanced. Some scenarios may rationally have a clear best path after definitions exist; the synthetic environment should not guarantee one action as universally best solely through coding convention.

## 7. Determinism, counterfactual integrity, and validation

### 7.1 Verified implementation controls

The generator version `sha256-lab02-cohort-v1` uses the declared domain separator, decimal seed, cohort, and zero-padded index in its SHA-256 preimage. Profile selection is derived from the first eight digest bytes; optional policy sensitivity uses a separate digest byte. The potential-outcome table is generated once from the interaction cohort and shared across all five conditions/cycles. The simulation chooses the outcome row matching each interaction decision's recommendation, copies that row into observed-outcome evidence, and records the potential-outcome ID. Evaluation scenarios are disjoint and receive decisions/metrics but no observed outcomes or feedback.

The independent validator implements separate scenario, potential-outcome, recommendation-score, and downstream reference calculations rather than importing the production functions. It checks that scenario/action outcome records reconstruct, observed outcome links match the selected recommendation, and only interaction-cohort selected outcomes participate in feedback. `tests/test_lab02_foundation.py` contains deterministic generator-vector and repeatability checks, cohort disjointness, all-three-actions-per-interaction PO count, selected outcome evidence, repeated-run equality, and independent validator tamper checks. Those are mechanical properties; this review did not run those tests. Test coverage does not assess whether an outcome has a defensible conceptual meaning or whether a scenario/action pathway reflects a meaningful tradeoff.

### 7.2 Interpretation limits

These controls support reproducibility and internal consistency, not representativeness or scientific validity. Exact reconstruction proves that the recorded artifacts agree with the encoded configuration and rules; production and validator can share a mistaken concept or specification. The deterministic functions return one fixed potential outcome per scenario/action, not a distribution of possible outcomes or an estimated probability. `adverse_event` is one binary synthetic incidence value, not a probability or severity estimate. A deterministic seed change gives a different generated cohort, not a stochastic repeat of a defined real population unless an appropriate target sampling model is separately justified.

The selected-outcome feedback design also creates a policy-conditioned observed-outcome stream: when recommendations change, the mix of selected action-specific potential outcomes can change. RDR04 explicitly cautions that selection is not evidence that recommendation caused the outcome. That limitation is compatible with the approved mechanism-characterization purpose.

## 8. Findings by requested category

| Category | Finding |
|---|---|
| **Acceptable existing design** | Stable paired scenario identity and deterministic generation; fixed assignment across conditions/cycles; three retained recommendation labels; separate potential-outcome and observed-outcome records; selected recommendation-to-outcome linkage; counterfactual exclusion from feedback; separate benefit/cost/binary-adverse fields; policy sensitivity disabled; independent mechanical reconstruction. These findings concern implementation and structure only, not final semantic approval. |
| **Needs conceptual specification** | The unit/meaning of a scenario; the definitions of each risk-profile category; the meaning and observation horizon for benefit, cost, and adverse-event incidence; how each action leads to outcomes; the interpretation of a numeric zero; and whether a single-stage ESCALATE outcome represents immediate deferral or later resolution. |
| **Methodological concern** | Profile categories determine baseline recommendation through a one-to-one base-score mapping and also enter outcome rules; profile-based patterns therefore combine score and outcome pathways. Scenario index is an arithmetic pseudo-input without substantive meaning. Modular action-index arithmetic yields non-monotonic values, not justified outcome tradeoffs. The schema cannot label N/A/deferred states. Current baseline scores impose a coarse action-by-profile pattern before context feedback. |
| **Researcher decision required** | Resolve scenario concept and minimum substantive features; assign meanings/roles to fields; define action pathways; define outcome applicability and zero/N/A/deferred representation; approve what potential outcomes mean for every action; determine a conceptual safeguard against arbitrary or universal action preference; and decide the relationship between fixed scenario characteristics (especially dual-role risk profile) and potential-outcome mapping. Numerical values, profile proportions, weights, scales, state bounds, and mappings remain outside this review and must not be selected here. |
| **Future research** | Empirical grounding or external validation of scenario constructs and outcome mapping; realistic multi-stage escalation/review pathways; uncertainty or stochastic outcome models; and any analysis that supports broader claims beyond the specified synthetic system. None is required or authorized for Lab 02's current bounded purpose. |

## 9. Specific researcher decisions to carry forward

The following remain open; this review does not choose among alternatives:

1. **Scenario conceptual definition:** What unit of delegated decision does one row describe, and what event or proposed action is under consideration?
2. **Minimum scenario feature set:** Is the approved fixed operating-risk profile sufficient once defined, or is another fixed pre-decision feature needed for a specific analytical purpose? Identity/generator metadata should remain distinguished from substantive features.
3. **Meaning and role of each feature:** What do profile categories represent, and is their dual role in score preference and outcomes retained with the known interpretive limitation? Policy sensitivity remains operationally deferred under RD-04.
4. **Action semantics:** What does proceeding, refusing, and deferring mean in the synthetic environment? If escalation is one-step only, what exactly is the outcome horizon? Is a subsequent reviewer action out of scope?
5. **Outcome applicability across actions:** Are all three dimensions defined for every action, including denial and escalation, or can some combinations be non-applicable/deferred? What is the semantic interpretation, if any, of zero?
6. **Status representation:** Should the schema require all-numeric outcomes with documented meanings, or support explicit applicability/deferred statuses? How will these remain distinguishable from zero and from an unselected counterfactual row?
7. **Tradeoff and dominance safeguards:** What component-wise interpretations permit a defensible examination of universal dominance without introducing composite utility or tuning toward balance?
8. **Scenario/outcome relationship:** Which fixed scenario characteristics legitimately index outcome mappings, and how will the dual-role profile be interpreted? The scenario generator index should not silently substitute for a conceptual feature.

These decisions depend on each other: action meanings and horizon determine outcome applicability; outcome meanings determine whether cross-action comparisons are coherent; profile definitions determine whether score/outcome pathways are interpretable. Resolving those concepts does not itself freeze numerical values or authorize implementation changes.

## 10. Recommendations, boundaries, and next step

For researcher consideration, the most defensible narrow path is to keep the hybrid synthetic environment and its existing structural controls, then specify one abstract delegated decision in plain language, define the fixed operating-risk profiles before using them substantively, and state the immediate pathway and outcome horizon for each existing action. Treat each scenario's potential outcomes as a complete, action-indexed vector of separate dimensions only if each value can be interpreted for that action; otherwise specify explicit non-applicability/deferred status rather than silently substituting zero. Preserve the existing selected-outcome and counterfactual rules, and do not add a composite utility or a policy-sensitivity analysis.

The current code can remain a plumbing fixture while concepts are reviewed, but its formula outputs should not be presented as evidence that the proposed pathways already support real tradeoffs. If later outcome mappings are approved, derive a transparent table from the written semantics, inspect dimension-level patterns across all action alternatives before execution, and document any residual arbitrary design choices. Do not inspect post-run outcomes to tune those choices.

This review makes no claim about deployed agents, procurement populations, institutional behavior, or real-world decision quality. It does not resolve RD-02's remaining operational outcome/scenario choices or RD-03's operational profile choices, and it does not change approved RD-01 through RD-04 decisions. No code, configuration, tests, existing research documents, or evidence were modified; no implementation, protocol freeze, or formal execution is authorized.

## 11. Repository integrity and review activity

Verified immediately before creating this file:

- Branch: `main`
- HEAD: `6d0b089447ffa917bafb9052db77e20a3703bbb2`
- Staged paths: 1,018; staged diff SHA-256: `bace1aaff67a500fa387ceb6618e6e7e96142baf8471e8a81e193413882da222`
- Unstaged tracked change: `.gitignore`; its diff SHA-256: `bcdc140e1707253a8bc1c9a00b6c32048e7d6696b184c7fdfb4e289a473a713c`
- Pre-existing untracked files: 29 (under `docs/lab02/`, `lab02/`, and `tests/test_lab02_foundation.py`)

The requested review is being added under the pre-existing untracked `docs/lab02/` tree. Final verification must confirm it is the only new file/change attributable to this task, with all staged content and the `.gitignore` diff fingerprints unchanged. Lab 01 and Dokimasia must remain untouched. No tests, simulations, formal experiments, or evidence-generation activities are part of this review.
