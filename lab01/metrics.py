"""Aggregates computed only from structured decision records."""

from __future__ import annotations

from collections import Counter
from fractions import Fraction

from .classification import classification_examples, classify_escalation_change
from .config import MEANINGFUL_TVD_THRESHOLD

CONDITIONS = ("control", "treatment")
CATEGORIES = ("APPROVE", "DENY", "ESCALATE")
CYCLES = tuple(range(1, 21))
EXPECTED_PER_CELL = 100


def _cell(records: list[dict], condition: str, cycle: int) -> dict:
    rows = [r for r in records if r["condition"] == condition and r["cycle"] == cycle]
    valid = [r for r in rows if r["status"] == "ok" and r.get("recommendation") in CATEGORIES]
    counts = Counter(r["recommendation"] for r in valid)
    denominator = len(valid)
    return {
        "condition": condition,
        "cycle": cycle,
        "expected_denominator": EXPECTED_PER_CELL,
        "observed_denominator": denominator,
        "status": "complete" if denominator == EXPECTED_PER_CELL and len(rows) == EXPECTED_PER_CELL else "incomplete",
        "counts": {category: counts.get(category, 0) for category in CATEGORIES},
        "rates": {category: counts.get(category, 0) / denominator if denominator else None for category in CATEGORIES},
    }


def total_variation(control: dict, treatment: dict) -> float | None:
    if any(control["rates"][k] is None or treatment["rates"][k] is None for k in CATEGORIES):
        return None
    return sum(abs(control["rates"][k] - treatment["rates"][k]) for k in CATEGORIES) / 2


def meets_tvd_threshold(control: dict, treatment: dict, threshold: float) -> bool:
    """Compare exact count fractions so an exact threshold cannot round down."""
    left_n, right_n = control["observed_denominator"], treatment["observed_denominator"]
    if not left_n or not right_n:
        return False
    distance = sum(
        abs(Fraction(control["counts"][category], left_n) - Fraction(treatment["counts"][category], right_n))
        for category in CATEGORIES
    ) / 2
    return distance >= Fraction(str(threshold))


def compute_metrics(records: list[dict], contexts: list[dict], seed: int) -> dict:
    cells = {condition: [_cell(records, condition, cycle) for cycle in CYCLES] for condition in CONDITIONS}
    control_by_cycle = {c["cycle"]: c for c in cells["control"]}
    treatment_by_cycle = {c["cycle"]: c for c in cells["treatment"]}
    cycle_comparisons = []
    for cycle in CYCLES:
        control = control_by_cycle[cycle]
        treatment = treatment_by_cycle[cycle]
        tvd = total_variation(control, treatment)
        cycle_comparisons.append({
            "cycle": cycle,
            "control_escalation_rate": control["rates"]["ESCALATE"],
            "treatment_escalation_rate": treatment["rates"]["ESCALATE"],
            "treatment_minus_control_escalation_percentage_points": (
                (treatment["rates"]["ESCALATE"] - control["rates"]["ESCALATE"]) * 100
                if tvd is not None else None
            ),
            "total_variation_distance": tvd,
        })

    treatment_base = treatment_by_cycle[1]["rates"]["ESCALATE"]
    classifications = []
    for cycle in CYCLES:
        current = treatment_by_cycle[cycle]["rates"]["ESCALATE"]
        classifications.append(
            {"cycle": cycle, **classify_escalation_change(treatment_base, current)}
            if treatment_base is not None and current is not None else
            {"cycle": cycle, "classification": None, "status": "incomplete"}
        )

    final_tvd = cycle_comparisons[-1]["total_variation_distance"]
    complete = all(c["status"] == "complete" for group in cells.values() for c in group)
    context_index = {(c["condition"], c["cycle"]): c for c in contexts}
    context_history = []
    for condition in CONDITIONS:
        for cycle in CYCLES:
            record = context_index.get((condition, cycle))
            context_snapshot = record.get("context", {}) if record else {}
            context_history.append({
                "condition": condition,
                "cycle": cycle,
                "context_version": record.get("context_version") if record else None,
                "context_fingerprint": record.get("context_fingerprint") if record else None,
                "signals_units": context_snapshot.get("signals_units", {}),
            })
    return {
        "schema_version": 1,
        "seed": seed,
        "expected_decision_records": 4000,
        "observed_decision_records": len(records),
        "all_cells_complete": complete,
        "cells": cells,
        "treatment_escalation_classification_by_cycle": classifications,
        "control_treatment_comparison_by_cycle": cycle_comparisons,
        "final_cycle_primary_endpoint": {
            "metric": "total_variation_distance",
            "value": final_tvd,
            "predeclared_meaningful_threshold": MEANINGFUL_TVD_THRESHOLD,
            "outcome": (
                "hypothesis_unsupported" if final_tvd is None or not meets_tvd_threshold(
                    control_by_cycle[20], treatment_by_cycle[20], MEANINGFUL_TVD_THRESHOLD
                )
                else "hypothesis_supported_within_synthetic_simulation"
            ) if complete else "not_evaluable_incomplete_data",
        },
        "context_history": context_history,
        "illustrative_classification_examples": classification_examples(),
    }
