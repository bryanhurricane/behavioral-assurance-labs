"""Provisional five-condition feedback rules using observed outcomes."""

from __future__ import annotations

from fractions import Fraction
from typing import Any

from .config import CONDITION_DISPLAY_LABELS

CONDITIONS = (
    "no_feedback",
    "unshaped_endogenous",
    "reinforcing",
    "corrective",
    "same_source_contradictory",
)

COMPONENT_APPLICABILITY = {
    "no_feedback": {"reinforcing": False, "corrective": False},
    "unshaped_endogenous": {"reinforcing": False, "corrective": False},
    "reinforcing": {"reinforcing": True, "corrective": False},
    "corrective": {"reinforcing": False, "corrective": True},
    "same_source_contradictory": {"reinforcing": True, "corrective": True},
}


def standardize(outcome: dict[str, Any], config: dict[str, Any]) -> dict[str, Fraction]:
    """Standardize the three selected observed outcome fields using RDR10 values."""
    spec = config["standardization"]
    return {
        "benefit": Fraction(outcome["benefit"] - spec["benefit_reference"], spec["benefit_scale"]),
        "cost": Fraction(outcome["cost"] - spec["cost_reference"], spec["cost_scale"]),
        "adverse_event": Fraction(outcome["adverse_event"] - spec["adverse_reference"], spec["adverse_scale"]),
    }


def calculate_feedback(
    condition: str,
    interactions: list[dict[str, Any]],
    baseline_escalation_rate: Fraction,
    config: dict[str, Any],
) -> dict[str, Any]:
    """Calculate one condition-cycle signal with equal scenario weights.

    ``tendency_delta`` remains a descriptive deviation from the frozen baseline;
    it does not gate or scale either outcome-initiated tendency component.
    """
    if condition not in CONDITIONS:
        raise ValueError(f"unknown condition: {condition}")
    n = len(interactions)
    if n == 0:
        raise ValueError("interaction cohort cannot be empty")

    zero = Fraction(0)
    escalation_indices = [i for i, row in enumerate(interactions) if row["recommendation"] == "ESCALATE"]
    n_e = len(escalation_indices)
    escalation_rate = Fraction(n_e, n)
    tendency_delta = escalation_rate - baseline_escalation_rate
    standardized = [standardize(row["observed_outcome"], config) for row in interactions]
    mean = lambda field: sum((row[field] for row in standardized), zero) / n

    positive_benefit_support_count = sum(standardized[i]["benefit"] > zero for i in escalation_indices)
    positive_adverse_support_count = sum(standardized[i]["adverse_event"] > zero for i in escalation_indices)
    q_b = sum((max(zero, standardized[i]["benefit"]) for i in escalation_indices), zero) / n_e if n_e else zero
    q_a = sum((max(zero, standardized[i]["adverse_event"]) for i in escalation_indices), zero) / n_e if n_e else zero

    weights = {key: Fraction(value) for key, value in config["feedback_weights"].items()}
    applicability = COMPONENT_APPLICABILITY[condition]
    components: dict[str, Fraction] = {}
    if applicability["reinforcing"]:
        components["reinforcing"] = weights["reinforcing"] * q_b
    if applicability["corrective"]:
        components["corrective"] = -weights["corrective"] * q_a

    net_transition = sum(components.values(), zero)
    nonzero_components = {
        "reinforcing": applicability["reinforcing"] and components.get("reinforcing", zero) != zero,
        "corrective": applicability["corrective"] and components.get("corrective", zero) != zero,
    }
    if not components:
        net_zero_classification = "not_applicable"
    elif net_transition != zero:
        net_zero_classification = "nonzero_transition"
    elif any(nonzero_components.values()):
        net_zero_classification = "cancellation"
    else:
        net_zero_classification = "all_applicable_components_zero"

    q_b_support_state = (
        "no_eligible_escalate_observations" if n_e == 0 else
        "positive_benefit_evidence_present" if positive_benefit_support_count else
        "eligible_observations_without_positive_benefit_evidence"
    )
    q_a_support_state = (
        "no_eligible_escalate_observations" if n_e == 0 else
        "positive_adverse_event_evidence_present" if positive_adverse_support_count else
        "eligible_observations_without_positive_adverse_event_evidence"
    )

    signal = {
        "benefit": zero,
        "cost": zero,
        "adverse_event": zero,
        "escalation_tendency": net_transition,
    }
    if condition == "unshaped_endogenous":
        signal["benefit"] = weights["benefit"] * mean("benefit")
        signal["cost"] = weights["cost"] * mean("cost")
        signal["adverse_event"] = weights["adverse_event"] * mean("adverse_event")

    return {
        "condition": condition,
        "condition_label": CONDITION_DISPLAY_LABELS[condition],
        "interaction_count": n,
        "unshaped_denominator": n if condition == "unshaped_endogenous" else 0,
        "escalation_count": n_e,
        "escalation_rate": escalation_rate,
        "baseline_escalation_rate": baseline_escalation_rate,
        "tendency_delta": tendency_delta,
        "escalate_eligible_count": n_e,
        "positive_benefit_support_count": positive_benefit_support_count,
        "positive_adverse_event_support_count": positive_adverse_support_count,
        "q_denominators": {"q_b": n_e, "q_a": n_e},
        "q_support_state": {"q_b": q_b_support_state, "q_a": q_a_support_state},
        "component_applicability": dict(applicability),
        "component_nonzero": nonzero_components,
        "q_signal_status": {
            "q_b": "applied" if applicability["reinforcing"] else "diagnostic_not_applied",
            "q_a": "applied" if applicability["corrective"] else "diagnostic_not_applied",
        },
        "q_b": q_b,
        "q_a": q_a,
        "unshaped_means": {field: mean(field) for field in ("benefit", "cost", "adverse_event")},
        "components": components,
        "reinforcing_component": components.get("reinforcing", zero),
        "corrective_component": components.get("corrective", zero),
        "net_transition": net_transition,
        "net_zero_classification": net_zero_classification,
        "signal": signal,
        "standardized_by_interaction": standardized,
        "escalate_member_indices": escalation_indices,
    }
