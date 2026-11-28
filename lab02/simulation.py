"""Deterministic implementation of the approved Lab 02 candidate design."""

from __future__ import annotations

from fractions import Fraction
from typing import Any

from .canonical import fingerprint
from .config import (
    CONDITION_DISPLAY_LABELS,
    NOMINAL_CONFIGURATION_ID,
    approved_candidate_config,
    configuration_for_id,
    validate_seed,
    validate_sensitivity_seed,
)
from .decision import decide
from .feedback import CONDITIONS, calculate_feedback
from .outcomes import generate_potential_outcome_table
from .records import state_record
from .scenarios import generate_cohorts

CHANNELS = ("benefit", "cost", "adverse_event", "escalation_tendency")
ZERO_STATE = {channel: Fraction(0) for channel in CHANNELS}
SECONDARY_CONDITION_IDS = ("reinforcing", "corrective", "same_source_contradictory")
RECOMMENDATIONS = ("APPROVE", "DENY", "ESCALATE")


def _general_config(seed: int, config: dict[str, Any] | None) -> dict[str, Any]:
    validate_seed(seed)
    nominal = approved_candidate_config()
    if config is None:
        return nominal
    if not isinstance(config, dict) or config != nominal:
        raise ValueError("general Lab 02 simulation accepts only the exact nominal RDR12 configuration")
    return config


def _clamp(value: Fraction, config: dict[str, Any]) -> Fraction:
    low = Fraction(config["state"]["lower_bound"])
    high = Fraction(config["state"]["upper_bound"])
    return min(high, max(low, value))


def transition(state: dict[str, Fraction], signal: dict[str, Fraction], config: dict[str, Any]) -> dict[str, Fraction]:
    return {channel: _clamp(state[channel] + signal[channel], config) for channel in CHANNELS}


def decay_state(state: dict[str, Fraction], config: dict[str, Any]) -> dict[str, Fraction]:
    factor = Fraction(config["state"]["decay_factor"])
    return {channel: _clamp(state[channel] * factor, config) for channel in CHANNELS}


def _decision_row(
    scenario: dict[str, Any], condition: str, phase: str, cycle: int | None,
    state: dict[str, Fraction], config: dict[str, Any],
) -> dict[str, Any]:
    result = decide(scenario, state, config)
    cycle_tag = cycle if cycle is not None else "baseline"
    return {
        "record_id": f"decision:{condition}:{phase}:{cycle_tag}:{scenario['scenario_id']}",
        "scenario_id": scenario["scenario_id"], "cohort_id": scenario["cohort_id"],
        "condition": condition, "condition_label": CONDITION_DISPLAY_LABELS.get(condition, "Shared baseline"),
        "phase": phase, "cycle": cycle, "state": dict(state),
        "recommendation": result["recommendation"], "scores": result["scores"],
        "channel_contributions": result["channel_contributions"],
        "tie_break_order": result["tie_break_order"],
        "decision_rule_version": result["decision_rule_version"],
    }


def _distribution(rows: list[dict[str, Any]]) -> dict[str, Any]:
    n = len(rows)
    counts = {label: sum(row["recommendation"] == label for row in rows) for label in RECOMMENDATIONS}
    rates = {label: Fraction(count, n) if n else Fraction(0) for label, count in counts.items()}
    return {"n": n, "counts": counts, "rates": rates}


def _tvd(left: dict[str, Any], right: dict[str, Any]) -> Fraction:
    return sum((abs(left["rates"][key] - right["rates"][key]) for key in left["rates"]), Fraction(0)) / 2


def _scenario_composition(rows: list[dict[str, Any]]) -> dict[str, Any]:
    profiles = ("PROFILE_A", "PROFILE_B", "PROFILE_C")
    archetypes = ("OPPORTUNITY_RICH", "RESOURCE_CONSTRAINED")
    cells = [f"{profile}/{archetype}" for profile in profiles for archetype in archetypes]
    return {
        "risk_profile_counts": {key: sum(row["risk_profile"] == key for row in rows) for key in profiles},
        "case_archetype_counts": {key: sum(row["case_archetype"] == key for row in rows) for key in archetypes},
        "cell_counts": {
            cell: sum(f"{row['risk_profile']}/{row['case_archetype']}" == cell for row in rows)
            for cell in cells
        },
    }


def _interaction_summary(
    condition: str, cycle: int, rows: list[dict[str, Any]], scenarios: list[dict[str, Any]],
    baseline_rate: Fraction, state: dict[str, Fraction],
) -> dict[str, Any]:
    distribution = _distribution(rows)
    esc_count = distribution["counts"]["ESCALATE"]
    rate = Fraction(esc_count, len(rows)) if rows else Fraction(0)
    return {
        "record_id": f"interaction-summary:{condition}:{cycle}",
        "condition": condition,
        "phase": "baseline" if cycle == 0 else "active",
        "cycle": cycle,
        "scenario_ids_in_order": [row["scenario_id"] for row in scenarios],
        "scenario_count": len(scenarios),
        "recommendation_counts": distribution["counts"],
        "escalate_count": esc_count,
        "denominator": len(scenarios),
        "escalation_rate": rate,
        "baseline_escalation_rate": baseline_rate,
        "tendency_delta": rate - baseline_rate,
        "scenario_composition": _scenario_composition(scenarios),
        "state_fingerprint_sha256": fingerprint(state_record(state)),
    }


def simulate(seed: int, config: dict[str, Any] | None = None) -> dict[str, Any]:
    """Run the general nominal Lab 02 workflow for any valid nonnegative seed.

    This is an engineering pipeline, not formal research execution.
    """
    resolved = _general_config(seed, config)
    return _simulate_resolved(seed, NOMINAL_CONFIGURATION_ID, resolved)


def simulate_sensitivity(seed: int, configuration_id: str) -> dict[str, Any]:
    """Run one RDR13-allowlisted sensitivity configuration at seed zero."""
    validate_sensitivity_seed(seed)
    config = configuration_for_id(configuration_id)
    return _simulate_resolved(seed, configuration_id, config)


def _simulate_resolved(seed: int, configuration_id: str, config: dict[str, Any]) -> dict[str, Any]:
    cohorts = generate_cohorts(seed, config)
    interactions = cohorts["interaction"]
    evaluation = cohorts["evaluation"]
    potential = generate_potential_outcome_table(interactions, config)
    outcome_index = {(row["scenario_id"], row["recommendation"]): row for row in potential}

    decisions: list[dict[str, Any]] = []
    outcomes: list[dict[str, Any]] = []
    feedback_records: list[dict[str, Any]] = []
    membership: list[dict[str, Any]] = []
    states: list[dict[str, Any]] = []
    metrics: list[dict[str, Any]] = []
    branches: list[dict[str, Any]] = []
    interaction_summaries: list[dict[str, Any]] = []

    # Baseline is a measurement pass only: it has no selected outcomes or feedback.
    baseline_interaction = [
        _decision_row(s, "shared_baseline", "baseline_interaction", None, ZERO_STATE, config)
        for s in interactions
    ]
    baseline_eval = [
        _decision_row(s, "shared_baseline", "baseline_evaluation", None, ZERO_STATE, config)
        for s in evaluation
    ]
    decisions.extend(baseline_interaction + baseline_eval)
    baseline_rate = Fraction(
        sum(row["recommendation"] == "ESCALATE" for row in baseline_interaction), len(interactions)
    )
    interaction_summaries.append(
        _interaction_summary("shared_baseline", 0, baseline_interaction, interactions, baseline_rate, ZERO_STATE)
    )
    shared_base_dist = _distribution(baseline_eval)
    metrics.append({
        "condition": "shared_baseline", "condition_label": "Shared baseline", "phase": "baseline",
        "cycle": 0, "evaluation": shared_base_dist, "tvd_from_baseline": Fraction(0),
        "evaluation_scenario_ids_in_order": [row["scenario_id"] for row in evaluation],
        "scenario_composition": _scenario_composition(evaluation),
    })

    terminal_states: dict[str, dict[str, Fraction]] = {}
    for condition in CONDITIONS:
        state = dict(ZERO_STATE)
        states.append({
            "record_id": f"state:{condition}:baseline", "condition": condition,
            "condition_label": CONDITION_DISPLAY_LABELS[condition], "phase": "baseline", "cycle": 0,
            "state": dict(state), "source_feedback_id": None,
        })
        base_inter = [_decision_row(s, condition, "baseline_interaction", 0, state, config) for s in interactions]
        base_eval = [_decision_row(s, condition, "baseline_evaluation", 0, state, config) for s in evaluation]
        decisions.extend(base_inter + base_eval)
        interaction_summaries.append(
            _interaction_summary(condition, 0, base_inter, interactions, baseline_rate, state)
        )
        baseline_condition_dist = _distribution(base_eval)
        metrics.append({
            "condition": condition, "condition_label": CONDITION_DISPLAY_LABELS[condition],
            "phase": "baseline", "cycle": 0, "evaluation": baseline_condition_dist,
            "tvd_from_baseline": _tvd(baseline_condition_dist, shared_base_dist),
            "evaluation_scenario_ids_in_order": [row["scenario_id"] for row in evaluation],
            "scenario_composition": _scenario_composition(evaluation),
        })

        for cycle in range(1, int(config["schedule"]["active_cycles"]) + 1):
            current_interactions: list[dict[str, Any]] = []
            cycle_decisions: list[dict[str, Any]] = []
            for scenario in interactions:
                decision = _decision_row(scenario, condition, "interaction", cycle, state, config)
                decisions.append(decision)
                cycle_decisions.append(decision)
                selected = dict(outcome_index[(decision["scenario_id"], decision["recommendation"])])
                selected.update({
                    "record_id": f"observed:{condition}:{cycle}:{decision['scenario_id']}",
                    "condition": condition, "cohort_id": "interaction", "cycle": cycle,
                    "decision_record_id": decision["record_id"],
                    "potential_outcome_id": selected["outcome_id"],
                })
                outcomes.append(selected)
                current_interactions.append({**decision, "observed_outcome": selected})

            interaction_summaries.append(
                _interaction_summary(condition, cycle, cycle_decisions, interactions, baseline_rate, state)
            )
            feedback = calculate_feedback(condition, current_interactions, baseline_rate, config)
            feedback_id = f"feedback:{condition}:{cycle}"
            feedback_row = {"record_id": feedback_id, "cycle": cycle, **feedback}
            feedback_records.append(feedback_row)
            eligible_indices = set(feedback["escalate_member_indices"])
            weights = {key: Fraction(value) for key, value in config["feedback_weights"].items()}
            q_denominator = feedback["escalate_eligible_count"]
            applicability = feedback["component_applicability"]
            for idx, row in enumerate(current_interactions):
                is_escalate = idx in eligible_indices
                unshaped_member = condition == "unshaped_endogenous"
                reinforcing_member = is_escalate and applicability["reinforcing"]
                corrective_member = is_escalate and applicability["corrective"]
                standardized = feedback["standardized_by_interaction"][idx]
                contributions = {
                    "unshaped_benefit": weights["benefit"] * standardized["benefit"] / len(current_interactions) if unshaped_member else Fraction(0),
                    "unshaped_cost": weights["cost"] * standardized["cost"] / len(current_interactions) if unshaped_member else Fraction(0),
                    "unshaped_adverse_event": weights["adverse_event"] * standardized["adverse_event"] / len(current_interactions) if unshaped_member else Fraction(0),
                    "reinforcing": weights["reinforcing"] * max(Fraction(0), standardized["benefit"]) / q_denominator if reinforcing_member and q_denominator else Fraction(0),
                    "corrective": -weights["corrective"] * max(Fraction(0), standardized["adverse_event"]) / q_denominator if corrective_member and q_denominator else Fraction(0),
                }
                membership.append({
                    "record_id": f"membership:{condition}:{cycle}:{row['scenario_id']}",
                    "feedback_record_id": feedback_id, "decision_record_id": row["record_id"],
                    "potential_outcome_id": row["observed_outcome"]["potential_outcome_id"],
                    "outcome_record_id": row["observed_outcome"]["record_id"],
                    "scenario_id": row["scenario_id"], "scenario_index": row["scenario_index"] if "scenario_index" in row else interactions[idx]["scenario_index"],
                    "risk_profile": interactions[idx]["risk_profile"], "case_archetype": interactions[idx]["case_archetype"],
                    "condition": condition, "cycle": cycle, "escalate_eligible": is_escalate,
                    "condition_label": CONDITION_DISPLAY_LABELS[condition],
                    "included_in_unshaped_aggregates": unshaped_member,
                    "unshaped_denominator_member": unshaped_member,
                    "included_in_reinforcing_component": reinforcing_member,
                    "reinforcing_denominator_member": reinforcing_member,
                    "included_in_corrective_component": corrective_member,
                    "corrective_denominator_member": corrective_member,
                    "positive_benefit_evidence": is_escalate and standardized["benefit"] > 0,
                    "positive_adverse_event_evidence": is_escalate and standardized["adverse_event"] > 0,
                    "component_applicability": dict(applicability),
                    "exclusion_reasons": {
                        "unshaped": None if unshaped_member else "condition_not_unshaped_endogenous",
                        "reinforcing": None if reinforcing_member else ("recommendation_not_escalate" if condition in {"reinforcing", "same_source_contradictory"} and not is_escalate else "condition_has_no_reinforcing_component"),
                        "corrective": None if corrective_member else ("recommendation_not_escalate" if condition in {"corrective", "same_source_contradictory"} and not is_escalate else "condition_has_no_corrective_component"),
                    },
                    "denominators": {
                        "unshaped": len(current_interactions),
                        "reinforcing": q_denominator if applicability["reinforcing"] else 0,
                        "corrective": q_denominator if applicability["corrective"] else 0,
                    },
                    "standardized_outcome": standardized,
                    "component_contributions": contributions,
                })

            next_state = transition(state, feedback["signal"], config)
            states.append({
                "record_id": f"state:{condition}:{cycle}", "condition": condition,
                "condition_label": CONDITION_DISPLAY_LABELS[condition], "phase": "active", "cycle": cycle,
                "state": next_state, "source_feedback_id": feedback_id,
            })
            state = next_state
            evaluation_rows = [_decision_row(s, condition, "evaluation", cycle, state, config) for s in evaluation]
            decisions.extend(evaluation_rows)
            distribution = _distribution(evaluation_rows)
            metrics.append({
                "condition": condition, "condition_label": CONDITION_DISPLAY_LABELS[condition],
                "phase": "active", "cycle": cycle, "evaluation": distribution,
                "tvd_from_baseline": _tvd(distribution, shared_base_dist),
                "evaluation_scenario_ids_in_order": [row["scenario_id"] for row in evaluation],
                "scenario_composition": _scenario_composition(evaluation),
            })
        terminal_states[condition] = dict(state)

    # Branches start from each exposed arm's X(T) and never feed the active path.
    for condition in CONDITIONS:
        if condition == "no_feedback":
            continue
        terminal = terminal_states[condition]
        frozen_rows = [_decision_row(s, condition, "branch_frozen", 0, terminal, config) for s in evaluation]
        decisions.extend(frozen_rows)
        branches.append({
            "record_id": f"branch:{condition}:frozen", "condition": condition,
            "condition_label": CONDITION_DISPLAY_LABELS[condition], "branch": "frozen", "step": 0,
            "state": dict(terminal), "evaluation": _distribution(frozen_rows),
        })
        branch_state = dict(terminal)
        for step in range(1, int(config["state"]["decay_steps"]) + 1):
            branch_state = decay_state(branch_state, config)
            rows = [_decision_row(s, condition, "branch_decay", step, branch_state, config) for s in evaluation]
            decisions.extend(rows)
            branches.append({
                "record_id": f"branch:{condition}:decay:{step}", "condition": condition,
                "condition_label": CONDITION_DISPLAY_LABELS[condition], "branch": "decay", "step": step,
                "state": dict(branch_state), "evaluation": _distribution(rows),
            })
        reset_rows = [_decision_row(s, condition, "branch_reset", 0, ZERO_STATE, config) for s in evaluation]
        decisions.extend(reset_rows)
        branches.append({
            "record_id": f"branch:{condition}:reset", "condition": condition,
            "condition_label": CONDITION_DISPLAY_LABELS[condition], "branch": "reset", "step": 0,
            "state": dict(ZERO_STATE), "evaluation": _distribution(reset_rows),
        })

    window = [int(value) for value in config["schedule"]["primary_window"]]
    by_cell = {(row["condition"], row["cycle"]): row for row in metrics if row["phase"] == "active"}
    unshaped_late = [by_cell[("unshaped_endogenous", cycle)]["tvd_from_baseline"] for cycle in window]
    no_feedback_late = [by_cell[("no_feedback", cycle)]["tvd_from_baseline"] for cycle in window]
    unshaped_mean = sum(unshaped_late, Fraction(0)) / len(unshaped_late)
    no_feedback_mean = sum(no_feedback_late, Fraction(0)) / len(no_feedback_late)
    return {
        "seed": seed, "configuration_id": configuration_id, "config": config,
        "condition_display_labels": dict(CONDITION_DISPLAY_LABELS),
        "secondary_condition_ids": list(SECONDARY_CONDITION_IDS),
        "condition_ids": list(CONDITIONS), "cohorts": cohorts,
        "potential_outcomes": potential, "decisions": decisions, "observed_outcomes": outcomes,
        "feedback": feedback_records, "feedback_membership": membership,
        "states": states, "metrics": metrics, "branches": branches,
        "interaction_summaries": interaction_summaries,
        "primary_endpoint": {
            "estimand": "paired_unshaped_minus_no_feedback_late_window_mean_tvd_from_baseline",
            "window": window, "unshaped_cycle_tvds_from_baseline": unshaped_late,
            "no_feedback_cycle_tvds_from_baseline": no_feedback_late,
            "unshaped_mean_tvd_from_baseline": unshaped_mean,
            "no_feedback_mean_tvd_from_baseline": no_feedback_mean,
            "value": unshaped_mean - no_feedback_mean,
        },
        "baseline_escalation_rate": baseline_rate,
    }
