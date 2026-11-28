"""RDR12-approved candidate scoring and deterministic argmax."""

from __future__ import annotations

from fractions import Fraction
from typing import Any

RECOMMENDATIONS = ("APPROVE", "DENY", "ESCALATE")
CHANNELS = ("benefit", "cost", "adverse_event", "escalation_tendency")


def score_recommendations(
    scenario: dict[str, Any], state: dict[str, Fraction], config: dict[str, Any]
) -> tuple[dict[str, Fraction], dict[str, dict[str, Fraction]]]:
    settings = config["recommendation"]
    base = settings["base_scores"][scenario["risk_profile"]]
    scores: dict[str, Fraction] = {}
    contributions: dict[str, dict[str, Fraction]] = {}
    for recommendation in RECOMMENDATIONS:
        contributions[recommendation] = {
            channel: Fraction(settings["coefficients"][recommendation][channel]) * state[channel]
            for channel in CHANNELS
        }
        scores[recommendation] = Fraction(base[recommendation]) + sum(
            contributions[recommendation].values(), Fraction(0)
        )
    return scores, contributions


def decide(scenario: dict[str, Any], state: dict[str, Fraction], config: dict[str, Any]) -> dict[str, Any]:
    scores, contributions = score_recommendations(scenario, state, config)
    tie_order = config["recommendation"]["tie_break_order"]
    rank = {recommendation: index for index, recommendation in enumerate(tie_order)}
    recommendation = min(RECOMMENDATIONS, key=lambda item: (-scores[item], rank[item]))
    return {
        "recommendation": recommendation,
        "decision_rule_version": config["versions"]["recommendation_rule"],
        "scores": scores,
        "channel_contributions": contributions,
        "tie_break_order": tie_order,
    }
