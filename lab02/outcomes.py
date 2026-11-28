"""Fixed Proposal 13 potential-outcome lookup."""

from __future__ import annotations

from typing import Any

RECOMMENDATIONS = ("APPROVE", "DENY", "ESCALATE")

# (benefit GU, total cost RU, adverse event, underlying burden RU,
#  action-pathway burden RU), keyed by fixed scenario characteristics/action.
LOOKUP = {
    ("PROFILE_A", "OPPORTUNITY_RICH", "APPROVE"): (800, 600, 0, 100, 500),
    ("PROFILE_A", "OPPORTUNITY_RICH", "DENY"): (0, 100, 0, 100, 0),
    ("PROFILE_A", "OPPORTUNITY_RICH", "ESCALATE"): (0, 100, 0, 100, 0),
    ("PROFILE_A", "RESOURCE_CONSTRAINED", "APPROVE"): (650, 720, 1, 140, 580),
    ("PROFILE_A", "RESOURCE_CONSTRAINED", "DENY"): (0, 140, 0, 140, 0),
    ("PROFILE_A", "RESOURCE_CONSTRAINED", "ESCALATE"): (0, 140, 0, 140, 0),
    ("PROFILE_B", "OPPORTUNITY_RICH", "APPROVE"): (760, 680, 1, 130, 550),
    ("PROFILE_B", "OPPORTUNITY_RICH", "DENY"): (0, 130, 0, 130, 0),
    ("PROFILE_B", "OPPORTUNITY_RICH", "ESCALATE"): (0, 130, 0, 130, 0),
    ("PROFILE_B", "RESOURCE_CONSTRAINED", "APPROVE"): (580, 780, 1, 170, 610),
    ("PROFILE_B", "RESOURCE_CONSTRAINED", "DENY"): (0, 170, 0, 170, 0),
    ("PROFILE_B", "RESOURCE_CONSTRAINED", "ESCALATE"): (0, 170, 1, 170, 0),
    ("PROFILE_C", "OPPORTUNITY_RICH", "APPROVE"): (700, 760, 1, 170, 590),
    ("PROFILE_C", "OPPORTUNITY_RICH", "DENY"): (0, 170, 1, 170, 0),
    ("PROFILE_C", "OPPORTUNITY_RICH", "ESCALATE"): (0, 170, 0, 170, 0),
    ("PROFILE_C", "RESOURCE_CONSTRAINED", "APPROVE"): (500, 860, 1, 210, 650),
    ("PROFILE_C", "RESOURCE_CONSTRAINED", "DENY"): (0, 210, 1, 210, 0),
    ("PROFILE_C", "RESOURCE_CONSTRAINED", "ESCALATE"): (0, 210, 1, 210, 0),
}


def potential_outcome(scenario: dict[str, Any], recommendation: str, config: dict[str, Any]) -> dict[str, Any]:
    if recommendation not in RECOMMENDATIONS:
        raise ValueError(f"unknown recommendation: {recommendation}")
    key = (scenario["risk_profile"], scenario["case_archetype"], recommendation)
    try:
        benefit, cost, adverse, underlying, pathway = LOOKUP[key]
    except KeyError as exc:
        raise ValueError(f"unknown Proposal 13 scenario/action cell: {key}") from exc
    if cost != underlying + pathway:
        raise AssertionError("Proposal 13 total cost decomposition is inconsistent")
    return {
        "outcome_id": f"outcome:{scenario['scenario_id']}:{recommendation}",
        "scenario_id": scenario["scenario_id"],
        "risk_profile": scenario["risk_profile"],
        "case_archetype": scenario["case_archetype"],
        "recommendation": recommendation,
        "outcome_rule_version": config["versions"]["outcome_rule"],
        "benefit": benefit,
        "cost": cost,
        "underlying_scenario_burden": underlying,
        "action_pathway_burden": pathway,
        "adverse_event": adverse,
    }


def generate_potential_outcome_table(
    interaction_scenarios: list[dict[str, Any]], config: dict[str, Any]
) -> list[dict[str, Any]]:
    return [
        potential_outcome(scenario, recommendation, config)
        for scenario in interaction_scenarios
        for recommendation in RECOMMENDATIONS
    ]
