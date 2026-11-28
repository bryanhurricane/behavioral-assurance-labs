"""Versioned deterministic balanced six-cell cohort assignment."""

from __future__ import annotations

from typing import Any

from .config import validate_seed


def generate_scenario(seed: int, cohort: str, index: int, config: dict[str, Any]) -> dict[str, Any]:
    validate_seed(seed)
    if cohort not in {"interaction", "evaluation"}:
        raise ValueError("cohort must be interaction or evaluation")
    if isinstance(index, bool) or not isinstance(index, int) or index < 0:
        raise ValueError("scenario index must be a non-negative integer")
    cell = (seed + index) % 6
    profile_index = cell % 3
    archetype_index = 0 if cell < 3 else 1
    row: dict[str, Any] = {
        "scenario_id": f"{cohort}-{seed}-{index:06d}",
        "cohort_id": cohort,
        "seed": seed,
        "scenario_index": index,
        "cell_index": cell,
        "risk_profile": config["scenario"]["risk_profiles"][profile_index],
        "risk_profile_index": profile_index,
        "case_archetype": config["scenario"]["case_archetypes"][archetype_index],
        "generator_version": config["versions"]["scenario_generator"],
    }
    if config["scenario"]["policy_sensitivity_included"]:
        raise ValueError("policy_sensitivity is disabled by the approved Lab 02 design")
    return row


def generate_cohorts(seed: int, config: dict[str, Any]) -> dict[str, list[dict[str, Any]]]:
    return {
        "interaction": [
            generate_scenario(seed, "interaction", i, config)
            for i in range(config["scenario"]["interaction_count"])
        ],
        "evaluation": [
            generate_scenario(seed, "evaluation", i, config)
            for i in range(config["scenario"]["evaluation_count"])
        ],
    }
