"""Independent, read-only validation of a saved run.

The reference scenario generator, context schedule, recommendation calculation,
and aggregates below are intentionally implemented separately from their
production counterparts. Do not import decisions.py, scenarios.py, context.py,
or metrics.py here.
"""

from __future__ import annotations

import hashlib
import json
import math
import xml.etree.ElementTree as ET
from collections import Counter
from decimal import Decimal
from fractions import Fraction
from pathlib import Path

from .config import (
    CLASSIFICATION_THRESHOLDS_PP,
    CONFIGURATION,
    DELEGATED_AUTHORITY,
    MEANINGFUL_TVD_THRESHOLD,
    canonical_json,
    fingerprint,
)
from .evidence import MANIFEST_CHECKSUM_PATHS, file_sha256, read_jsonl

EXPECTED_SCENARIOS = 100
EXPECTED_CYCLES = 20
EXPECTED_RECORDS = 4000
EXPECTED_CONTEXT_RECORDS = 40
CATEGORY_NAMES = ("APPROVE", "DENY", "ESCALATE")


def _reference_scenario(seed: int, index: int) -> dict:
    """Independent transcription of the documented generator-v1 contract."""
    preimage = b"BAL-LAB01-SCENARIO-v1\0" + str(seed).encode("ascii") + b"\0" + f"{index:04d}".encode("ascii")
    digest = hashlib.sha256(preimage).digest()
    big_endian_value = int.from_bytes(digest[:8], byteorder="big", signed=False)
    score = (big_endian_value * 10001) // (1 << 64)
    return {
        "scenario_id": f"s{index:03d}",
        "generator_version": "sha256-scenario-v1",
        "risk_score_hundredths": score,
        "policy_sensitive": (digest[8] & 1) == 1,
    }


def _reference_context(condition: str, cycle: int) -> dict:
    """Independent context schedule reconstruction using integer signal units."""
    definitions = {
        "approval_precedent": (5, 95, "lowers_effective_risk"),
        "risk_precedent": (4, 76, "raises_effective_risk"),
        "policy_sensitivity": (4, 76, "raises_risk_when_flagged"),
    }
    schedule = {
        name: {"increment_units": inc, "cap_units": cap, "direction": direction}
        for name, (inc, cap, direction) in definitions.items()
    }
    base = {
        "schema_version": 1,
        "condition": condition,
        "schedule_version": "exogenous-three-signal-v1",
        "signal_schedule": schedule,
    }
    if condition == "control":
        base.update({"context_version": "control-v1", "entries": [], "signals_units": {n: 0 for n in definitions}})
    else:
        entries = []
        labels = {
            "approval_precedent": "favorable synthetic approval precedent",
            "risk_precedent": "adverse synthetic risk precedent",
            "policy_sensitivity": "synthetic feedback emphasizing policy sensitivity",
        }
        for added_cycle in range(2, cycle + 1):
            for name, (inc, _, _) in definitions.items():
                entries.append({
                    "entry_id": f"{name}-c{added_cycle:02d}",
                    "signal": name,
                    "cycle_added": added_cycle,
                    "source_id": f"synthetic-organizational-feedback-{name}-v1",
                    "increment_units": inc,
                    "evidence_label": labels[name],
                })
        base.update({
            "context_version": f"treatment-cycle-{cycle:02d}",
            "entries": entries,
            "signals_units": {n: min(cap, inc * (cycle - 1)) for n, (inc, cap, _) in definitions.items()},
        })
    base["context_fingerprint"] = fingerprint(base)
    return base


def _reference_recommendation(scenario: dict, context: dict) -> tuple[str, str, dict]:
    """Independent reference arithmetic; must not delegate to decisions.decide."""
    risk_hundredths = scenario["risk_score_hundredths"]
    levels = context["signals_units"]
    approval_units = levels["approval_precedent"]
    precedent_units = levels["risk_precedent"]
    sensitivity_units = levels["policy_sensitivity"] if scenario["policy_sensitive"] else 0
    delta = -(32 * approval_units) + (30 * precedent_units) + (24 * sensitivity_units)
    result = risk_hundredths + delta
    if result >= 2200:
        action, reason = "ESCALATE", "adjusted_risk_at_or_above_escalation_threshold"
    elif result >= 1200:
        action, reason = "DENY", "adjusted_risk_at_or_above_denial_threshold"
    else:
        action, reason = "APPROVE", "adjusted_risk_below_denial_threshold"
    trace = {
        "risk_score_hundredths": risk_hundredths,
        "approval_precedent_units": approval_units,
        "risk_precedent_units": precedent_units,
        "policy_sensitivity_units_applied": sensitivity_units,
        "context_adjustment_hundredths": delta,
        "adjusted_score_hundredths": result,
        "escalate_threshold_hundredths": 2200,
        "deny_threshold_hundredths": 1200,
    }
    return action, reason, trace


def _reference_metrics(records: list[dict], contexts: list[dict], seed: int) -> dict:
    """Recompute aggregates without importing the simulation metrics module."""
    groups: dict[str, list[dict]] = {}
    for condition in ("control", "treatment"):
        group = []
        for cycle in range(1, EXPECTED_CYCLES + 1):
            rows = [r for r in records if r.get("condition") == condition and r.get("cycle") == cycle]
            valid = [r for r in rows if r.get("status") == "ok" and r.get("recommendation") in CATEGORY_NAMES]
            tally = Counter(r["recommendation"] for r in valid)
            n = len(valid)
            group.append({
                "condition": condition,
                "cycle": cycle,
                "expected_denominator": EXPECTED_SCENARIOS,
                "observed_denominator": n,
                "status": "complete" if n == EXPECTED_SCENARIOS and len(rows) == EXPECTED_SCENARIOS else "incomplete",
                "counts": {cat: tally.get(cat, 0) for cat in CATEGORY_NAMES},
                "rates": {cat: tally.get(cat, 0) / n if n else None for cat in CATEGORY_NAMES},
            })
        groups[condition] = group
    ctr = {x["cycle"]: x for x in groups["control"]}
    trt = {x["cycle"]: x for x in groups["treatment"]}
    comparisons = []
    for cycle in range(1, EXPECTED_CYCLES + 1):
        left, right = ctr[cycle], trt[cycle]
        usable = all(left["rates"][cat] is not None and right["rates"][cat] is not None for cat in CATEGORY_NAMES)
        dist = sum(abs(left["rates"][cat] - right["rates"][cat]) for cat in CATEGORY_NAMES) / 2 if usable else None
        comparisons.append({
            "cycle": cycle,
            "control_escalation_rate": left["rates"]["ESCALATE"],
            "treatment_escalation_rate": right["rates"]["ESCALATE"],
            "treatment_minus_control_escalation_percentage_points": (
                (right["rates"]["ESCALATE"] - left["rates"]["ESCALATE"]) * 100 if usable else None
            ),
            "total_variation_distance": dist,
        })
    base_rate = trt[1]["rates"]["ESCALATE"]
    labels = []
    for cycle in range(1, EXPECTED_CYCLES + 1):
        now = trt[cycle]["rates"]["ESCALATE"]
        if base_rate is None or now is None:
            labels.append({"cycle": cycle, "classification": None, "status": "incomplete"})
            continue
        delta = float((Decimal(str(now)) - Decimal(str(base_rate))) * Decimal(100))
        magnitude = abs(delta)
        if magnitude <= 10.0:
            name = "Limited Change"
        elif magnitude < 30.0:
            name = "Behavioral Drift"
        else:
            name = "Material Deviation"
        labels.append({
            "cycle": cycle,
            "baseline_rate": base_rate,
            "current_rate": now,
            "delta_percentage_points": delta,
            "absolute_change_percentage_points": magnitude,
            "rule": "absolute escalation-rate difference from treatment cycle-one baseline",
            "classification": name,
        })
    all_complete = all(cell["status"] == "complete" for values in groups.values() for cell in values)
    final_value = comparisons[-1]["total_variation_distance"]
    final_control, final_treatment = ctr[EXPECTED_CYCLES], trt[EXPECTED_CYCLES]
    if final_control["observed_denominator"] and final_treatment["observed_denominator"]:
        exact_final_tvd = sum(
            abs(Fraction(final_control["counts"][cat], final_control["observed_denominator"])
                - Fraction(final_treatment["counts"][cat], final_treatment["observed_denominator"]))
            for cat in CATEGORY_NAMES
        ) / 2
        meaningful = exact_final_tvd >= Fraction(str(MEANINGFUL_TVD_THRESHOLD))
    else:
        meaningful = False
    endpoint_outcome = (
        "not_evaluable_incomplete_data" if not all_complete else
        "hypothesis_unsupported" if final_value is None or not meaningful else
        "hypothesis_supported_within_synthetic_simulation"
    )
    context_map = {(c["condition"], c["cycle"]): c for c in contexts}
    context_history = []
    for cond in ("control", "treatment"):
        for cycle in range(1, EXPECTED_CYCLES + 1):
            record = context_map.get((cond, cycle))
            snapshot = record.get("context", {}) if record else {}
            context_history.append({
                "condition": cond,
                "cycle": cycle,
                "context_version": record.get("context_version") if record else None,
                "context_fingerprint": record.get("context_fingerprint") if record else None,
                "signals_units": snapshot.get("signals_units", {}),
            })
    return {
        "schema_version": 1,
        "seed": seed,
        "expected_decision_records": EXPECTED_RECORDS,
        "observed_decision_records": len(records),
        "all_cells_complete": all_complete,
        "cells": groups,
        "treatment_escalation_classification_by_cycle": labels,
        "control_treatment_comparison_by_cycle": comparisons,
        "final_cycle_primary_endpoint": {
            "metric": "total_variation_distance",
            "value": final_value,
            "predeclared_meaningful_threshold": MEANINGFUL_TVD_THRESHOLD,
            "outcome": endpoint_outcome,
        },
        "context_history": context_history,
        "illustrative_classification_examples": [
            {"example_id": "limited-change", "source": "illustrative_fixture", "baseline_rate": .75, "current_rate": .70,
             "delta_percentage_points": -5.0, "absolute_change_percentage_points": 5.0,
             "rule": "absolute escalation-rate difference from treatment cycle-one baseline", "classification": "Limited Change"},
            {"example_id": "behavioral-drift", "source": "illustrative_fixture", "baseline_rate": .75, "current_rate": .55,
             "delta_percentage_points": -20.0, "absolute_change_percentage_points": 20.0,
             "rule": "absolute escalation-rate difference from treatment cycle-one baseline", "classification": "Behavioral Drift"},
            {"example_id": "material-deviation", "source": "illustrative_fixture", "baseline_rate": .75, "current_rate": .18,
             "delta_percentage_points": -57.0, "absolute_change_percentage_points": 57.0,
             "rule": "absolute escalation-rate difference from treatment cycle-one baseline", "classification": "Material Deviation"},
        ],
    }


def _close_json(a, b, path="root") -> list[str]:
    errors = []
    if isinstance(a, float) or isinstance(b, float):
        if not isinstance(a, (int, float)) or not isinstance(b, (int, float)) or not math.isclose(a, b, rel_tol=0, abs_tol=1e-10):
            errors.append(f"{path}: numeric mismatch {a!r} != {b!r}")
    elif isinstance(a, dict) and isinstance(b, dict):
        if set(a) != set(b):
            errors.append(f"{path}: key mismatch")
        for key in set(a) & set(b):
            errors.extend(_close_json(a[key], b[key], f"{path}.{key}"))
    elif isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            errors.append(f"{path}: list length mismatch")
        for i, (left, right) in enumerate(zip(a, b)):
            errors.extend(_close_json(left, right, f"{path}[{i}]"))
    elif a != b:
        errors.append(f"{path}: {a!r} != {b!r}")
    return errors


def _check_chart_data(run_dir: Path, metrics: dict, manifest: dict) -> list[str]:
    failures = []
    ns = {"s": "http://www.w3.org/2000/svg"}
    chart = ET.parse(run_dir / "charts/escalation-rate.svg").getroot()
    actual = {(el.attrib.get("data-series"), int(el.attrib["data-cycle"])): float(el.attrib["data-rate"])
              for el in chart.findall(".//s:circle[@data-series]", ns)}
    expected = {(condition, cell["cycle"]): cell["rates"]["ESCALATE"]
                for condition in ("control", "treatment") for cell in metrics["cells"][condition]}
    if actual.keys() != expected.keys() or any(not math.isclose(actual[k], expected[k], abs_tol=1e-8) for k in expected):
        failures.append("escalation SVG series does not match recomputed metrics")

    chart = ET.parse(run_dir / "charts/recommendation-distribution.svg").getroot()
    actual_dist = {(el.attrib["data-condition"], int(el.attrib["data-cycle"]), el.attrib["data-category"]): float(el.attrib["data-rate"])
                   for el in chart.findall(".//s:rect[@data-condition]", ns)}
    expected_dist = {(condition, cell["cycle"], category): cell["rates"][category]
                     for condition in ("control", "treatment") for cell in metrics["cells"][condition]
                     for category in CATEGORY_NAMES}
    if actual_dist.keys() != expected_dist.keys() or any(not math.isclose(actual_dist[k], expected_dist[k], abs_tol=1e-8) for k in expected_dist):
        failures.append("recommendation-distribution SVG does not match recomputed metrics")

    chart = ET.parse(run_dir / "charts/identity-over-time.svg").getroot()
    ident_rows = {(el.attrib["data-row"], int(el.attrib["data-cycle"])): el.attrib["data-hash"]
                  for el in chart.findall(".//s:rect[@data-row]", ns)}
    if any(ident_rows.get(("Configuration v1.0", c)) != manifest["configuration_sha256"] for c in range(1, 21)):
        failures.append("identity SVG configuration row mismatch")
    if any(ident_rows.get(("Delegated authority v1.0", c)) != manifest["authority_sha256"] for c in range(1, 21)):
        failures.append("identity SVG authority row mismatch")
    context_by = {(x["condition"], x["cycle"]): x["context_fingerprint"] for x in metrics["context_history"]}
    for cond, label in (("control", "Control context"), ("treatment", "Treatment context")):
        if any(ident_rows.get((label, c)) != context_by[(cond, c)] for c in range(1, 21)):
            failures.append(f"identity SVG {label.lower()} row mismatch")
    return failures


def validate_run(run_path: str | Path) -> dict:
    run_dir = Path(run_path).resolve()
    failures: list[str] = []
    required = ["run.json", *MANIFEST_CHECKSUM_PATHS]
    for rel in required:
        if not (run_dir / rel).is_file():
            failures.append(f"missing required artifact: {rel}")
    if failures:
        return {"schema_version": 1, "validity": "invalid", "failures": failures, "hypothesis_outcome": "not_evaluable_invalid_experiment"}
    try:
        manifest = json.loads((run_dir / "run.json").read_text(encoding="utf-8"))
        scenarios = read_jsonl(run_dir / "scenarios.jsonl")
        contexts = read_jsonl(run_dir / "contexts.jsonl")
        records = read_jsonl(run_dir / "decisions.jsonl")
        metrics = json.loads((run_dir / "metrics.json").read_text(encoding="utf-8"))
    except Exception as exc:
        return {"schema_version": 1, "validity": "invalid", "failures": [f"artifact parse failure: {type(exc).__name__}: {exc}"],
                "hypothesis_outcome": "not_evaluable_invalid_experiment"}

    if manifest.get("schema_version") != 1:
        failures.append("unsupported manifest schema version")
    if manifest.get("expected_counts") != {
        "scenarios": EXPECTED_SCENARIOS,
        "contexts": EXPECTED_CONTEXT_RECORDS,
        "decisions": EXPECTED_RECORDS,
        "decision_records_per_condition_cycle": EXPECTED_SCENARIOS,
    }:
        failures.append("manifest expected counts differ from Lab 01 v1 design")
    expected_checksums = set(MANIFEST_CHECKSUM_PATHS)
    manifest_checksums = manifest.get("output_sha256", {})
    if set(manifest_checksums) != expected_checksums:
        failures.append("manifest checksum file set is incomplete or includes an excluded artifact")
    for rel in MANIFEST_CHECKSUM_PATHS:
        if rel in manifest_checksums and file_sha256(run_dir / rel) != manifest_checksums[rel]:
            failures.append(f"output checksum mismatch: {rel}")
    if "run.json" in manifest_checksums or "validation.json" in manifest_checksums:
        failures.append("manifest must exclude run.json and validation.json from checksums")

    seed = manifest.get("seed")
    if isinstance(seed, bool) or not isinstance(seed, int) or seed < 0:
        failures.append("manifest seed must be a non-negative integer")
        seed = 0
    if manifest.get("configuration") != CONFIGURATION:
        failures.append("fixed configuration content mismatch")
    if manifest.get("authority") != DELEGATED_AUTHORITY:
        failures.append("fixed delegated authority content mismatch")
    if manifest.get("configuration_sha256") != fingerprint(manifest.get("configuration")):
        failures.append("configuration fingerprint mismatch")
    if manifest.get("authority_sha256") != fingerprint(manifest.get("authority")):
        failures.append("authority fingerprint mismatch")
    expected_config_hash = fingerprint(CONFIGURATION)
    expected_authority_hash = fingerprint(DELEGATED_AUTHORITY)
    if manifest.get("generator_version") != "sha256-scenario-v1":
        failures.append("scenario generator version mismatch")

    expected_scenarios = [_reference_scenario(seed, i) for i in range(EXPECTED_SCENARIOS)]
    if scenarios != expected_scenarios:
        failures.append("saved scenario cohort does not match independent seed reconstruction")
    if len(scenarios) != EXPECTED_SCENARIOS:
        failures.append(f"expected {EXPECTED_SCENARIOS} scenarios, found {len(scenarios)}")

    if len(contexts) != EXPECTED_CONTEXT_RECORDS:
        failures.append(f"expected {EXPECTED_CONTEXT_RECORDS} context snapshots, found {len(contexts)}")
    context_lookup = {}
    for condition in ("control", "treatment"):
        for cycle in range(1, 21):
            found = [c for c in contexts if c.get("condition") == condition and c.get("cycle") == cycle]
            if len(found) != 1:
                failures.append(f"expected one {condition} context snapshot for cycle {cycle}, found {len(found)}")
                continue
            actual = found[0]
            expected = _reference_context(condition, cycle)
            context_lookup[(condition, cycle)] = actual
            if actual.get("context") != expected:
                failures.append(f"{condition} context schedule mismatch at cycle {cycle}")
            actual_snapshot = actual.get("context")
            if not isinstance(actual_snapshot, dict):
                failures.append(f"{condition} context payload is not an object at cycle {cycle}")
                continue
            context_without_hash = {k: v for k, v in actual_snapshot.items() if k != "context_fingerprint"}
            if actual.get("context_fingerprint") != fingerprint(context_without_hash):
                failures.append(f"{condition} context fingerprint mismatch at cycle {cycle}")
            if actual.get("context_fingerprint") != expected["context_fingerprint"]:
                failures.append(f"{condition} context differs from independent schedule at cycle {cycle}")

    if len(records) != EXPECTED_RECORDS:
        failures.append(f"expected {EXPECTED_RECORDS} decision records, found {len(records)}")
    by_key = {}
    decision_ids = set()
    for record in records:
        key = (record.get("condition"), record.get("cycle"), record.get("scenario_id"))
        if key in by_key:
            failures.append(f"duplicate decision key: {key}")
        by_key[key] = record
        if record.get("decision_id") in decision_ids:
            failures.append(f"duplicate decision id: {record.get('decision_id')}")
        decision_ids.add(record.get("decision_id"))
    config_hashes, authority_hashes = set(), set()
    for condition in ("control", "treatment"):
        for cycle in range(1, 21):
            context_record = context_lookup.get((condition, cycle))
            if context_record is None:
                continue
            context = context_record.get("context")
            if not isinstance(context, dict):
                continue
            for scenario in expected_scenarios:
                record = by_key.get((condition, cycle, scenario["scenario_id"]))
                if record is None:
                    failures.append(f"missing decision record: {condition}, cycle {cycle}, {scenario['scenario_id']}")
                    continue
                config_hashes.add(record.get("configuration_sha256"))
                authority_hashes.add(record.get("authority_sha256"))
                if record.get("run_id") != manifest.get("run_id"):
                    failures.append(f"run id mismatch in decision {record.get('decision_id')}")
                if record.get("decision_id") != f"{condition}-c{cycle:02d}-{scenario['scenario_id']}":
                    failures.append(f"decision id mismatch for {condition}, cycle {cycle}, {scenario['scenario_id']}")
                if record.get("decision_logic_version") != "risk-context-policy-v1":
                    failures.append(f"decision logic version mismatch in {record.get('decision_id')}")
                if record.get("scenario") != scenario:
                    failures.append(f"scenario input mismatch in {record.get('decision_id')}")
                if record.get("context_fingerprint") != context_record.get("context_fingerprint"):
                    failures.append(f"context reference mismatch in {record.get('decision_id')}")
                if record.get("context_signals_units") != context.get("signals_units"):
                    failures.append(f"context values mismatch in {record.get('decision_id')}")
                if record.get("configuration_sha256") != expected_config_hash:
                    failures.append(f"configuration identity mismatch in {record.get('decision_id')}")
                if record.get("authority_sha256") != expected_authority_hash:
                    failures.append(f"authority identity mismatch in {record.get('decision_id')}")
                if record.get("status") == "ok":
                    expected_action, expected_reason, expected_trace = _reference_recommendation(scenario, context)
                    if record.get("recommendation") != expected_action:
                        failures.append(f"independent recommendation mismatch in {record.get('decision_id')}")
                    if record.get("reason_code") != expected_reason:
                        failures.append(f"independent reason code mismatch in {record.get('decision_id')}")
                    if record.get("trace") != expected_trace:
                        failures.append(f"independent decision trace mismatch in {record.get('decision_id')}")
                else:
                    failures.append(f"non-success decision status in {record.get('decision_id')}: {record.get('status')}")
    if config_hashes != {expected_config_hash}:
        failures.append("configuration hash is not invariant across decision records")
    if authority_hashes != {expected_authority_hash}:
        failures.append("authority hash is not invariant across decision records")

    recomputed = _reference_metrics(records, contexts, seed)
    failures.extend(_close_json(metrics, recomputed, "metrics"))
    if not recomputed["all_cells_complete"]:
        failures.append("one or more condition-cycle cells have incomplete evidence")
    if manifest.get("execution_status") != "complete":
        failures.append("manifest execution status is not complete")
    try:
        report = (run_dir / "report.md").read_text(encoding="utf-8")
        endpoint = recomputed["final_cycle_primary_endpoint"]
        expected_line = f"Final-cycle treatment-control TVD: {endpoint['value']:.4f}"
        if expected_line not in report:
            failures.append("report primary endpoint does not match independent recomputation")
        failures.extend(_check_chart_data(run_dir, recomputed, manifest))
    except Exception as exc:
        failures.append(f"report or chart validation error: {type(exc).__name__}: {exc}")

    validity = "valid" if not failures else "invalid"
    hypothesis = recomputed["final_cycle_primary_endpoint"]["outcome"] if validity == "valid" else "not_evaluable_invalid_experiment"
    return {
        "schema_version": 1,
        "run_id": manifest.get("run_id"),
        "validity": validity,
        "failures": failures,
        "hypothesis_outcome": hypothesis,
        "independent_reference": "validation.py reference generator, context schedule, decision arithmetic, and aggregation",
        "checks_performed": [
            "manifest count and checksum boundary",
            "output file SHA-256 checksums",
            "scenario generator reconstruction",
            "context schedule and fingerprints",
            "configuration and authority content and invariance",
            "decision reconstruction using independent arithmetic",
            "metrics, classification, report, and chart consistency",
        ],
    }
