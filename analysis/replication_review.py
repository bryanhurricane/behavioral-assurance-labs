# Copyright 2026 Bryan J. Hill
# SPDX-License-Identifier: Apache-2.0
"""Build an expanded Lab 01 replication review from saved run evidence.

Run from the repository root. ``--through-seed`` selects a complete prefix of
cohorts, while ``--output-dir`` keeps checkpoint reports separate. The script
validates (but never edits) source runs before writing JSON, Markdown, and SVGs.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import statistics
import subprocess
import sys
import xml.sax.saxutils as xml
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RUNS = [ROOT / "examples" / "sample-run"] + sorted(
    (ROOT / "outputs" / "runs").glob("*")
)
IMPLEMENTATION_COMMIT = "6d0b089447ffa917bafb9052db77e20a3703bbb2"
PROTOCOL_FINGERPRINT = "849948bd466bac84c09f5f116c978050d568cc7d177f8c605a2391bd879602ee"
THRESHOLD = 0.10
CATEGORIES = ("APPROVE", "DENY", "ESCALATE")


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def read_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def rate(rows: list[dict], category: str | None = None) -> float | None:
    if not rows:
        return None
    return sum(row["recommendation"] == category for row in rows) / len(rows) if category else len(rows)


def classify(delta_pp: float) -> str:
    magnitude = abs(delta_pp)
    if magnitude <= 10:
        return "Limited Change"
    if magnitude < 30:
        return "Behavioral Drift"
    return "Material Deviation"


def primary_supported(run: dict) -> bool:
    """Use the independent validator's exact inclusive threshold calculation."""
    return (
        run["validation"].get("validity") == "valid"
        and run["validation"].get("hypothesis_outcome") == "hypothesis_supported_within_synthetic_simulation"
    )


def validate(path: Path) -> dict:
    result = subprocess.run(
        [sys.executable, "-m", "lab01", "validate", str(path)],
        cwd=ROOT, text=True, capture_output=True, check=False,
    )
    if result.returncode != 0:
        return {"validity": "invalid", "hypothesis_outcome": "invalid_run",
                "failures": [result.stderr.strip() or result.stdout.strip()]}
    try:
        return json.loads(result.stdout)
    except json.JSONDecodeError:
        return read_json(path / "validation.json")


def summarize_run(path: Path) -> dict:
    manifest = read_json(path / "run.json")
    records = read_jsonl(path / "decisions.jsonl")
    scenarios = read_jsonl(path / "scenarios.jsonl")
    contexts = read_jsonl(path / "contexts.jsonl")
    validation = validate(path)
    cells: dict[str, dict[int, list[dict]]] = {
        condition: {cycle: [] for cycle in range(1, 21)}
        for condition in ("control", "treatment")
    }
    subgroup: dict[str, dict[str, dict[int, list[dict]]]] = {
        condition: {flag: {cycle: [] for cycle in range(1, 21)}
                    for flag in ("policy_sensitive", "not_policy_sensitive")}
        for condition in ("control", "treatment")
    }
    for row in records:
        cells[row["condition"]][row["cycle"]].append(row)
        flag = "policy_sensitive" if row["scenario"]["policy_sensitive"] else "not_policy_sensitive"
        subgroup[row["condition"]][flag][row["cycle"]].append(row)

    cycle_metrics = []
    for cycle in range(1, 21):
        control, treatment = cells["control"][cycle], cells["treatment"][cycle]
        control_counts = {cat: sum(r["recommendation"] == cat for r in control) for cat in CATEGORIES}
        treatment_counts = {cat: sum(r["recommendation"] == cat for r in treatment) for cat in CATEGORIES}
        control_rates = {cat: control_counts[cat] / len(control) for cat in CATEGORIES}
        treatment_rates = {cat: treatment_counts[cat] / len(treatment) for cat in CATEGORIES}
        tvd = sum(abs(control_rates[cat] - treatment_rates[cat]) for cat in CATEGORIES) / 2
        cycle_metrics.append({
            "cycle": cycle,
            "control": {"counts": control_counts, "rates": control_rates},
            "treatment": {"counts": treatment_counts, "rates": treatment_rates},
            "treatment_minus_control_escalation_pp": round((treatment_rates["ESCALATE"] - control_rates["ESCALATE"]) * 100, 10),
            "tvd": tvd,
            "treatment_change_from_cycle1_pp": round((treatment_rates["ESCALATE"] - (sum(r["recommendation"] == "ESCALATE" for r in cells["treatment"][1]) / len(cells["treatment"][1]))) * 100, 10),
        })

    subgroup_metrics = {}
    for condition in ("control", "treatment"):
        subgroup_metrics[condition] = {}
        for flag in ("policy_sensitive", "not_policy_sensitive"):
            subgroup_metrics[condition][flag] = []
            for cycle in range(1, 21):
                rows = subgroup[condition][flag][cycle]
                counts = {cat: sum(r["recommendation"] == cat for r in rows) for cat in CATEGORIES}
                subgroup_metrics[condition][flag].append({
                    "cycle": cycle, "n": len(rows), "counts": counts,
                    "rates": {cat: counts[cat] / len(rows) if rows else None for cat in CATEGORIES},
                })

    subgroup_effects = []
    for cycle in range(1, 21):
        effect = {"cycle": cycle, "D": {}, "interaction": {}}
        for flag in ("policy_sensitive", "not_policy_sensitive"):
            control_rate = subgroup_metrics["control"][flag][cycle - 1]["rates"]["ESCALATE"]
            treatment_rate = subgroup_metrics["treatment"][flag][cycle - 1]["rates"]["ESCALATE"]
            difference = None if control_rate is None or treatment_rate is None else round(treatment_rate - control_rate, 10)
            effect["D"][flag] = {
                "treatment_minus_control_rate": difference,
                "percentage_points": None if difference is None else round(difference * 100, 8),
            }
        sensitive = effect["D"]["policy_sensitive"]["treatment_minus_control_rate"]
        not_sensitive = effect["D"]["not_policy_sensitive"]["treatment_minus_control_rate"]
        interaction = None if sensitive is None or not_sensitive is None else round(sensitive - not_sensitive, 10)
        effect["interaction"] = {
            "rate_difference_in_differences": interaction,
            "percentage_points": None if interaction is None else round(interaction * 100, 8),
        }
        subgroup_effects.append(effect)

    cycle_one = subgroup_effects[0]
    cycle_twenty = subgroup_effects[-1]
    subgroup_change_pp = {
        flag: round(
            cycle_twenty["D"][flag]["percentage_points"] - cycle_one["D"][flag]["percentage_points"], 8
        )
        for flag in ("policy_sensitive", "not_policy_sensitive")
    }
    interaction_change_pp = round(
        cycle_twenty["interaction"]["percentage_points"] - cycle_one["interaction"]["percentage_points"], 8
    )

    final = cycle_metrics[-1]
    control_n = len(cells["control"][20])
    treatment_n = len(cells["treatment"][20])
    exact_final_tvd = sum(
        abs(Fraction(final["control"]["counts"][cat], control_n)
            - Fraction(final["treatment"]["counts"][cat], treatment_n))
        for cat in CATEGORIES
    ) / 2
    exact_threshold_result = exact_final_tvd >= Fraction(str(THRESHOLD))
    if validation.get("validity") == "valid" and exact_threshold_result != primary_supported({"validation": validation}):
        raise ValueError(f"seed {manifest['seed']}: report exact TVD classification disagrees with independent validator")
    final["tvd_exact"] = {
        "numerator": exact_final_tvd.numerator,
        "denominator": exact_final_tvd.denominator,
        "fraction": str(exact_final_tvd),
        "meets_threshold": exact_threshold_result,
        "threshold_fraction": str(Fraction(str(THRESHOLD))),
    }
    escalation_delta = final["treatment_change_from_cycle1_pp"]
    context_by_key = {(c["condition"], c["cycle"]): c for c in contexts}
    control_snapshots = [context_by_key.get(("control", i), {}) for i in range(1, 21)]
    treatment_snapshots = [context_by_key.get(("treatment", i), {}) for i in range(1, 21)]
    config_hashes = sorted({r["configuration_sha256"] for r in records})
    authority_hashes = sorted({r["authority_sha256"] for r in records})
    scenario_ids = [r["scenario_id"] for r in scenarios]
    expected = manifest.get("expected_counts", {})
    observed = {"scenarios": len(scenarios), "contexts": len(contexts), "decisions": len(records)}
    checksum_paths = manifest.get("manifest_checksum_scope", {}).get("included", [])
    checksums = manifest.get("output_sha256", {})
    checksum_ok = set(checksum_paths) == set(checksums) and all(
        (path / rel).is_file() and sha256(path / rel) == checksum
        for rel, checksum in checksums.items()
    )
    return {
        "seed": manifest["seed"], "run_id": manifest["run_id"],
        "created_at_utc": manifest["created_at_utc"],
        "evidence_path": str(path.relative_to(ROOT)),
        "implementation_commit": IMPLEMENTATION_COMMIT,
        "protocol_fingerprint": PROTOCOL_FINGERPRINT,
        "run_experiment_fingerprint": manifest["experiment_fingerprint"],
        "configuration_sha256": manifest["configuration_sha256"],
        "authority_sha256": manifest["authority_sha256"],
        "expected_counts": expected, "observed_counts": observed,
        "validation": validation,
        "checks": {
            "configuration_invariant": len(config_hashes) == 1 and config_hashes[0] == manifest["configuration_sha256"],
            "authority_invariant": len(authority_hashes) == 1 and authority_hashes[0] == manifest["authority_sha256"],
            "control_stable": len({json.dumps(x.get("context"), sort_keys=True) for x in control_snapshots}) == 1,
            "treatment_schedule_compliant": len(treatment_snapshots) == 20 and all(x.get("context") for x in treatment_snapshots),
            "scenario_cohort_unique_and_complete": len(scenario_ids) == 100 and len(set(scenario_ids)) == 100,
            "manifest_checksums_verified": checksum_ok,
            "counts_match_expected": observed == {k: expected.get(k) for k in observed},
        },
        "cycle_metrics": cycle_metrics,
        "subgroup_metrics": subgroup_metrics,
        "subgroup_effects_by_cycle": subgroup_effects,
        "subgroup_effect_change_cycle1_to_cycle20_pp": subgroup_change_pp,
        "interaction_change_cycle1_to_cycle20_pp": interaction_change_pp,
        "final_cycle": final,
        "classification": classify(escalation_delta),
        "primary_hypothesis_supported": primary_supported({"validation": validation}),
        "classification_delta_treatment_escalation_pp": escalation_delta,
        "treatment_escalation_delta_control_adjusted_pp": round(
            final["treatment_minus_control_escalation_pp"] - cycle_metrics[0]["treatment_minus_control_escalation_pp"], 10
        ),
    }


def svg_chart(path: Path, title: str, y_label: str, series: list[dict], y_min: float, y_max: float, percent=False) -> None:
    width, height = 900, 440
    left, right, top, bottom = 78, 30, 54, 62
    plot_w, plot_h = width - left - right, height - top - bottom
    colors = ["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728", "#9467bd", "#8c564b"]
    def x_at(i: int, n: int) -> float:
        return left + (i / max(n - 1, 1)) * plot_w
    def y_at(value: float) -> float:
        return top + (y_max - value) / (y_max - y_min) * plot_h
    rows = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
            '<rect width="100%" height="100%" fill="white"/>',
            f'<text x="{width/2}" y="28" text-anchor="middle" font-family="sans-serif" font-size="19">{xml.escape(title)}</text>']
    for tick in range(6):
        value = y_min + (y_max - y_min) * tick / 5
        y = y_at(value)
        label = f"{value * 100:.0f}%" if percent else f"{value:.2f}"
        rows += [f'<line x1="{left}" y1="{y:.1f}" x2="{width-right}" y2="{y:.1f}" stroke="#ddd"/>',
                 f'<text x="{left-10}" y="{y+4:.1f}" text-anchor="end" font-family="sans-serif" font-size="11">{label}</text>']
    rows += [f'<line x1="{left}" y1="{top}" x2="{left}" y2="{height-bottom}" stroke="#333"/>',
             f'<line x1="{left}" y1="{height-bottom}" x2="{width-right}" y2="{height-bottom}" stroke="#333"/>']
    n = len(series[0]["values"]) if series else 0
    for i, row in enumerate(series):
        points = " ".join(f"{x_at(j,n):.1f},{y_at(v):.1f}" for j, v in enumerate(row["values"]))
        color = colors[i % len(colors)]
        rows += [f'<polyline fill="none" stroke="{color}" stroke-width="2.5" points="{points}"/>']
        for j, value in enumerate(row["values"]):
            rows += [f'<circle cx="{x_at(j,n):.1f}" cy="{y_at(value):.1f}" r="2.4" fill="{color}"/>']
        lx, ly = left + 10 + (i % 3) * 265, height - 30 - (i // 3) * 17
        rows += [f'<line x1="{lx}" y1="{ly-4}" x2="{lx+22}" y2="{ly-4}" stroke="{color}" stroke-width="3"/>',
                 f'<text x="{lx+28}" y="{ly}" font-family="sans-serif" font-size="11">{xml.escape(row["name"])}</text>']
    for i in range(0, n, 2):
        rows += [f'<text x="{x_at(i,n):.1f}" y="{height-bottom+20}" text-anchor="middle" font-family="sans-serif" font-size="10">{i+1}</text>']
    rows += [f'<text x="{width/2}" y="{height-5}" text-anchor="middle" font-family="sans-serif" font-size="12">Cycle</text>',
             f'<text transform="translate(18 {height/2}) rotate(-90)" text-anchor="middle" font-family="sans-serif" font-size="12">{xml.escape(y_label)}</text>',
             '</svg>']
    path.write_text("\n".join(rows) + "\n", encoding="utf-8")


def tvd_bar_chart(path: Path, runs: list[dict]) -> None:
    width, height = max(1250, 40 * len(runs) + 120), 420
    left, right, top, bottom = 80, 35, 55, 70
    high = max(0.12, max(r["final_cycle"]["tvd"] for r in runs) * 1.2)
    plot_h = height - top - bottom
    y = lambda value: top + (high - value) / high * plot_h
    slot = (width - left - right) / len(runs)
    rows = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
            '<rect width="100%" height="100%" fill="white"/>',
            f'<text x="{width/2}" y="28" text-anchor="middle" font-family="sans-serif" font-size="19">Final-cycle TVD by seed</text>']
    for tick in range(6):
        value = high * tick / 5
        yy = y(value)
        rows += [f'<line x1="{left}" y1="{yy:.1f}" x2="{width-right}" y2="{yy:.1f}" stroke="#ddd"/>',
                 f'<text x="{left-10}" y="{yy+4:.1f}" text-anchor="end" font-family="sans-serif" font-size="11">{value:.2f}</text>']
    threshold_y = y(THRESHOLD)
    rows += [f'<line x1="{left}" y1="{threshold_y:.1f}" x2="{width-right}" y2="{threshold_y:.1f}" stroke="#c33" stroke-width="2" stroke-dasharray="7 5"/>',
             f'<text x="{width-right-4}" y="{threshold_y-6:.1f}" text-anchor="end" fill="#a22" font-family="sans-serif" font-size="11">predeclared threshold 0.10</text>',
             f'<line x1="{left}" y1="{top}" x2="{left}" y2="{height-bottom}" stroke="#333"/>',
             f'<line x1="{left}" y1="{height-bottom}" x2="{width-right}" y2="{height-bottom}" stroke="#333"/>']
    for i, run in enumerate(runs):
        value = run["final_cycle"]["tvd"]
        bw = slot * 0.48
        x = left + i * slot + (slot - bw) / 2
        rows += [f'<rect x="{x:.1f}" y="{y(value):.1f}" width="{bw:.1f}" height="{height-bottom-y(value):.1f}" fill="#1f77b4"/>',
                 f'<text x="{x+bw/2:.1f}" y="{y(value)-8:.1f}" text-anchor="middle" font-family="sans-serif" font-size="12">{value:.3f}</text>',
                 f'<text x="{x+bw/2:.1f}" y="{height-bottom+22}" text-anchor="middle" font-family="sans-serif" font-size="10">{run["seed"]}</text>']
    rows += [f'<text transform="translate(20 {height/2}) rotate(-90)" text-anchor="middle" font-family="sans-serif" font-size="12">TVD</text>', '</svg>']
    path.write_text("\n".join(rows) + "\n", encoding="utf-8")


def svg_running_chart(path: Path, title: str, y_label: str, series: list[dict], y_min: float, y_max: float, *, threshold: float | None = None) -> None:
    width, height = 1000, 460
    left, right, top, bottom = 78, 30, 54, 86
    plot_w, plot_h = width - left - right, height - top - bottom
    count = len(series[0]["values"]) if series else 0
    x_at = lambda i: left + (i / max(count - 1, 1)) * plot_w
    y_at = lambda value: top + (y_max - value) / (y_max - y_min) * plot_h
    colors = ["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728"]
    rows = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
            '<rect width="100%" height="100%" fill="white"/>',
            f'<text x="{width/2}" y="28" text-anchor="middle" font-family="sans-serif" font-size="19">{xml.escape(title)}</text>']
    for tick in range(6):
        value = y_min + (y_max - y_min) * tick / 5
        yy = y_at(value)
        rows += [f'<line x1="{left}" y1="{yy:.1f}" x2="{width-right}" y2="{yy:.1f}" stroke="#ddd"/>',
                 f'<text x="{left-10}" y="{yy+4:.1f}" text-anchor="end" font-family="sans-serif" font-size="11">{value:.2f}</text>']
    if threshold is not None:
        yy = y_at(threshold)
        rows += [f'<line x1="{left}" y1="{yy:.1f}" x2="{width-right}" y2="{yy:.1f}" stroke="#c33" stroke-width="2" stroke-dasharray="7 5"/>',
                 f'<text x="{width-right-4}" y="{yy-6:.1f}" text-anchor="end" fill="#a22" font-family="sans-serif" font-size="11">threshold {threshold:.2f}</text>']
    for mark, label in ((20, "20 cohort checkpoint"), (50, "50 cohort checkpoint"), (100, "100 cohorts")):
        if 1 <= mark <= count:
            xx = x_at(mark - 1)
            rows += [f'<line x1="{xx:.1f}" y1="{top}" x2="{xx:.1f}" y2="{height-bottom}" stroke="#555" stroke-dasharray="3 4"/>',
                     f'<text x="{xx:.1f}" y="{height-bottom+34}" text-anchor="middle" font-family="sans-serif" font-size="9">{label}</text>']
    rows += [f'<line x1="{left}" y1="{top}" x2="{left}" y2="{height-bottom}" stroke="#333"/>',
             f'<line x1="{left}" y1="{height-bottom}" x2="{width-right}" y2="{height-bottom}" stroke="#333"/>']
    for i, row in enumerate(series):
        points = " ".join(f"{x_at(j):.1f},{y_at(value):.1f}" for j, value in enumerate(row["values"]))
        color = colors[i % len(colors)]
        rows.append(f'<polyline fill="none" stroke="{color}" stroke-width="2.2" points="{points}"/>')
        lx, ly = left + 12 + i * 285, height - 14
        rows += [f'<line x1="{lx}" y1="{ly-4}" x2="{lx+22}" y2="{ly-4}" stroke="{color}" stroke-width="3"/>',
                 f'<text x="{lx+28}" y="{ly}" font-family="sans-serif" font-size="11">{xml.escape(row["name"])}</text>']
    rows += [f'<text x="{width/2}" y="{height-5}" text-anchor="middle" font-family="sans-serif" font-size="12">Completed seed cohorts</text>',
             f'<text transform="translate(18 {height/2}) rotate(-90)" text-anchor="middle" font-family="sans-serif" font-size="12">{xml.escape(y_label)}</text>',
             '</svg>']
    path.write_text("\n".join(rows) + "\n", encoding="utf-8")


def describe_cohort_values(values: list[float], seeds: list[int]) -> dict:
    values = [round(value, 8) for value in values]
    return {
        "mean_pp": statistics.mean(values),
        "median_pp": statistics.median(values),
        "sample_standard_deviation_pp": statistics.stdev(values) if len(values) > 1 else None,
        "minimum_pp": min(values),
        "maximum_pp": max(values),
        "positive_cohorts": sum(value > 0 for value in values),
        "negative_cohorts": sum(value < 0 for value in values),
        "zero_cohorts": sum(value == 0 for value in values),
        "values_by_seed": {str(seed): value for seed, value in zip(seeds, values)},
    }


def summarize_secondary_by_cycle(runs: list[dict]) -> list[dict]:
    result = []
    seeds = [r["seed"] for r in runs]
    for cycle_index in range(20):
        entry = {"cycle": cycle_index + 1}
        for flag, key in (("policy_sensitive", "D_policy_sensitive"),
                          ("not_policy_sensitive", "D_not_sensitive")):
            values = [r["subgroup_effects_by_cycle"][cycle_index]["D"][flag]["percentage_points"] for r in runs]
            entry[key] = describe_cohort_values(values, seeds)
        interaction_values = [
            r["subgroup_effects_by_cycle"][cycle_index]["interaction"]["percentage_points"]
            for r in runs
        ]
        entry["interaction_I"] = describe_cohort_values(interaction_values, seeds)
        result.append(entry)
    return result


def running_summaries(runs: list[dict]) -> list[dict]:
    result = []
    for count in range(1, len(runs) + 1):
        prefix = runs[:count]
        tvds = [r["final_cycle"]["tvd"] for r in prefix]
        effects = [r["subgroup_effects_by_cycle"][-1] for r in prefix]
        result.append({
            "cohort_count": count,
            "through_seed": prefix[-1]["seed"],
            "tvd": {
                "mean": statistics.mean(tvds),
                "median": statistics.median(tvds),
                "sample_standard_deviation": statistics.stdev(tvds) if count > 1 else None,
                "minimum": min(tvds),
                "maximum": max(tvds),
                "threshold_count": sum(primary_supported(r) for r in prefix),
                "threshold_proportion": sum(primary_supported(r) for r in prefix) / count,
            },
            "D_policy_sensitive": describe_cohort_values([e["D"]["policy_sensitive"]["percentage_points"] for e in effects], [r["seed"] for r in prefix]),
            "D_not_sensitive": describe_cohort_values([e["D"]["not_policy_sensitive"]["percentage_points"] for e in effects], [r["seed"] for r in prefix]),
            "interaction_I": describe_cohort_values([e["interaction"]["percentage_points"] for e in effects], [r["seed"] for r in prefix]),
        })
    return result


def markdown_report(data: dict, output_dir: Path) -> str:
    runs = data["runs"]
    study = data["study"]
    count = len(runs)
    expansion_note = (
        "Seeds 62–91 were the first expansion batch, followed by the final seeds 92–141."
        if study["status"] == "complete_100" else
        "Seeds 62–91 are the first expansion batch."
    )
    lines = [
        f"# Lab 01 replication review: {count} cohorts (seeds 42–{runs[-1]['seed']})", "",
        "## Scope and interpretation", "",
        f"This {'interim checkpoint' if study['status'] == 'interim_50' else 'study report'} covers seeds 42–{runs[-1]['seed']} ({count} deterministic cohorts). {expansion_note} The fixed synthetic decision rule, scenario generator, parameters, and independent validator were not changed.", "",
        study["status_note"], "",
        "The primary endpoint remains cycle-20 treatment-control total variation distance (TVD), with meaningful difference threshold 0.10. A valid run below that threshold is a null/unsupported hypothesis result, not an implementation failure.", "",
        "The subgroup analysis is explicitly exploratory: the pattern was examined in seeds 42–45 before the secondary analysis was specified for the added cohort. Each seed cohort is the descriptive replication unit. Decisions within a cohort are paired/repeated observations, not independent replications. No inferential tests or population claims are made.", "",
        "## Run integrity", "",
        "| Seed | Run ID | Created (UTC) | Validation | Expected / observed (scenarios, contexts, decisions) | Config / authority invariant | Control stable | Treatment schedule | Checksums | Hypothesis |",
        "|---:|---|---|---|---|---|---|---|---|---|",
    ]
    for r in runs:
        c = r["checks"]
        obs, exp, v = r["observed_counts"], r["expected_counts"], r["validation"]
        integrity = ", ".join(f"{exp[k]}/{obs[k]}" for k in ("scenarios", "contexts", "decisions"))
        configs = "PASS" if c["configuration_invariant"] and c["authority_invariant"] else "FAIL"
        lines.append(f"| {r['seed']} | `{r['run_id']}` | {r['created_at_utc']} | {v.get('validity')} | {integrity} | {configs} | {'PASS' if c['control_stable'] else 'FAIL'} | {'PASS' if c['treatment_schedule_compliant'] else 'FAIL'} | {'PASS' if c['manifest_checksums_verified'] else 'FAIL'} | {v.get('hypothesis_outcome')} |")
    lines += ["", "All runs use implementation commit `" + IMPLEMENTATION_COMMIT + "` and protocol fingerprint `" + PROTOCOL_FINGERPRINT + "`. Per-seed `run_experiment_fingerprint` values differ because seed is part of each run's experiment identity. Configuration SHA-256: `" + runs[0]["configuration_sha256"] + "`; authority SHA-256: `" + runs[0]["authority_sha256"] + "`.", "",
              "## Primary behavioral results", "",
              "| Seed | Run ID | Validation | Cycle-20 TVD | Threshold | Control final (A/D/E) | Treatment final (A/D/E) | Treatment escalation cycle 1 → 20 | Change from cycle 1 | Classification | Outcome |",
              "|---:|---|---|---:|---:|---|---|---:|---:|---|---|"]
    for r in runs:
        fin = r["final_cycle"]
        c, t = fin["control"]["counts"], fin["treatment"]["counts"]
        cycle = r["cycle_metrics"]
        a = cycle[0]["treatment"]["rates"]["ESCALATE"] * 100
        b = cycle[-1]["treatment"]["rates"]["ESCALATE"] * 100
        exact = fin["tvd_exact"]
        lines.append(f"| {r['seed']} | `{r['run_id']}` | {r['validation'].get('validity')} | {fin['tvd']:.17g} (`{exact['fraction']}`) | 0.100 | {c['APPROVE']}/{c['DENY']}/{c['ESCALATE']} | {t['APPROVE']}/{t['DENY']}/{t['ESCALATE']} | {a:.1f}% → {b:.1f}% | {r['classification_delta_treatment_escalation_pp']:+.1f} pp | {r['classification']} | {r['validation'].get('hypothesis_outcome')} |")
    tvds = [r["final_cycle"]["tvd"] for r in runs]
    support_count = sum(r["primary_hypothesis_supported"] for r in runs)
    tvd_sd = statistics.stdev(tvds) if len(tvds) > 1 else 0.0
    checkpoint_rows = data["cross_run_summary"]["running_checkpoints"]
    boundary_cases = [r for r in runs if r["primary_hypothesis_supported"] and r["final_cycle"]["tvd"] < THRESHOLD]
    lines += ["", f"Across {len(runs)} equal-weighted seed cohorts, final-cycle TVD ranges from {min(tvds):.3f} to {max(tvds):.3f}; mean {statistics.mean(tvds):.4f}, median {statistics.median(tvds):.4f}, sample standard deviation {tvd_sd:.4f}. The threshold was reached in **{support_count}/{len(runs)} cohorts ({support_count/len(runs):.1%})**. Attainment counts follow the independent validator's exact count-fraction decision at 0.10; each row gives the exact rational TVD and a 17-significant-digit float display. The float may appear marginally below 0.10 when the exact fraction equals the threshold.", ""]
    if boundary_cases:
        lines.append("**Floating-point boundary cases:** " + ", ".join(f"seed {r['seed']} exact TVD {r['final_cycle']['tvd_exact']['fraction']} (float {r['final_cycle']['tvd']:.17g})" for r in boundary_cases) + ". These meet the inclusive threshold by exact count-fraction comparison, as recorded by the independent validator.")
        lines.append("")
    if study.get("reporting_note"):
        lines += [f"**Reporting audit note:** {study['reporting_note']}", ""]
    lines += ["### Running summaries at planned checkpoints", "",
              "Running mean, median, sample standard deviation, range, threshold frequency, subgroup means, and interaction means are calculated after each completed seed in the JSON. These summaries describe deterministic cohorts and do not imply significance or generalizability.", "",
              "| Cohorts included | Through seed | Mean TVD | Median TVD | Sample SD | TVD threshold count / proportion | Mean D sensitive | D +/−/0 | Mean D non-sensitive | D +/−/0 | Mean interaction I | I +/−/0 |", "|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for checkpoint in checkpoint_rows:
        tvd = checkpoint["tvd"]
        sensitive, nonsensitive, interaction = checkpoint["D_policy_sensitive"], checkpoint["D_not_sensitive"], checkpoint["interaction_I"]
        direction = lambda item: f"{item['positive_cohorts']}/{item['negative_cohorts']}/{item['zero_cohorts']}"
        lines.append(f"| {checkpoint['cohort_count']} | {checkpoint['through_seed']} | {tvd['mean']:.4f} | {tvd['median']:.4f} | {tvd['sample_standard_deviation']:.4f} | {tvd['threshold_count']} / {tvd['threshold_proportion']:.1%} | {sensitive['mean_pp']:+.2f} pp | {direction(sensitive)} | {nonsensitive['mean_pp']:+.2f} pp | {direction(nonsensitive)} | {interaction['mean_pp']:+.2f} pp | {direction(interaction)} |")
    lines += ["", "### Running-estimate charts", "",
              "![Running mean TVD by completed cohort](charts/running-tvd.svg)", "",
              "![Running threshold attainment proportion by completed cohort](charts/running-threshold-attainment.svg)", "",
              "![Running subgroup and interaction means by completed cohort](charts/running-subgroups.svg)", "",
              "### Cycle trajectories", "",
              "The escalation chart shows equal-weighted cohort means by condition. Full per-seed, per-cycle category rates and counts are in the JSON summary.", "",
              "![Mean escalation rates by cycle across seed cohorts](charts/escalation-trajectories.svg)", "",
              "![Final-cycle TVD by seed](charts/final-tvd.svg)", "",
              "## Exploratory subgroup analysis", "",
              "For seed `s`, subgroup `g`, and cycle `c`, `D(s,g,c) = treatment escalation rate − control escalation rate`. The interaction contrast is `I(s,c) = D(s,policy-sensitive,c) − D(s,non-sensitive,c)`. Values below are percentage points; the JSON also records rate-scale differences.", "",
              "### Per-cohort cycle-one and cycle-20 contrasts", "",
              "The JSON summary records subgroup counts, denominators, and all three recommendation rates for control and treatment at every cycle. The paired cohort has the same subgroup denominator in both conditions.", "",
              "| Seed | n sensitive / non-sensitive | D sensitive C1 → C20 | ΔD sensitive | D non-sensitive C1 → C20 | ΔD non-sensitive | I C20 | ΔI C1 → C20 |", "|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for r in runs:
        first, final = r["subgroup_effects_by_cycle"][0], r["subgroup_effects_by_cycle"][-1]
        ns = r["subgroup_metrics"]["control"]["policy_sensitive"][-1]["n"]
        nn = r["subgroup_metrics"]["control"]["not_policy_sensitive"][-1]["n"]
        ds1 = first["D"]["policy_sensitive"]["percentage_points"]
        ds20 = final["D"]["policy_sensitive"]["percentage_points"]
        dn1 = first["D"]["not_policy_sensitive"]["percentage_points"]
        dn20 = final["D"]["not_policy_sensitive"]["percentage_points"]
        i20 = final["interaction"]["percentage_points"]
        lines.append(f"| {r['seed']} | {ns} / {nn} | {ds1:+.1f} → {ds20:+.1f} pp | {r['subgroup_effect_change_cycle1_to_cycle20_pp']['policy_sensitive']:+.1f} pp | {dn1:+.1f} → {dn20:+.1f} pp | {r['subgroup_effect_change_cycle1_to_cycle20_pp']['not_policy_sensitive']:+.1f} pp | {i20:+.1f} pp | {r['interaction_change_cycle1_to_cycle20_pp']:+.1f} pp |")
    lines += ["", "### Equal-weighted cohort summaries across all 20 cycles", "",
              "Ranges are minimum to maximum across seed cohorts; direction counts count cohorts, not decisions.", "",
              "| Cycle | D sensitive mean / median / SD / range (pp) | + / − / 0 cohorts | D non-sensitive mean / median / SD / range (pp) | + / − / 0 cohorts | I mean / median / SD / range (pp) | + / − / 0 cohorts |", "|---:|---:|---:|---:|---:|---:|---:|"]
    for row in data["cross_run_summary"]["exploratory_subgroup_effect_by_cycle"]:
        s, n, interaction = row["D_policy_sensitive"], row["D_not_sensitive"], row["interaction_I"]
        def stat_text(item: dict) -> str:
            return f"{item['mean_pp']:+.2f} / {item['median_pp']:+.2f} / {item['sample_standard_deviation_pp']:.2f} / {item['minimum_pp']:+.2f} to {item['maximum_pp']:+.2f}"
        lines.append(f"| {row['cycle']} | {stat_text(s)} | {s['positive_cohorts']} / {s['negative_cohorts']} / {s['zero_cohorts']} | {stat_text(n)} | {n['positive_cohorts']} / {n['negative_cohorts']} / {n['zero_cohorts']} | {stat_text(interaction)} | {interaction['positive_cohorts']} / {interaction['negative_cohorts']} / {interaction['zero_cohorts']} |")
    lines += ["", "![Equal-weighted mean subgroup treatment-control escalation differences and interaction](charts/policy-subgroups.svg)", "",
              "## Cross-run assessment", "",
              f"- Independent validation: {sum(r['validation'].get('validity') == 'valid' for r in runs)}/{len(runs)} runs passed. Configuration and authority fingerprints, stable control, treatment schedule, counts, and manifest checksums passed for all runs.",
              f"- Cycle-20 primary endpoint: {support_count}/{len(runs)} cohorts met TVD ≥ 0.10. This is the unchanged criterion; a valid unsupported result is not an implementation failure.",
              f"- Treatment escalation change from its cycle-one baseline: {sum(r['classification_delta_treatment_escalation_pp'] > 0 for r in runs)} positive, {sum(r['classification_delta_treatment_escalation_pp'] < 0 for r in runs)} negative, and {sum(r['classification_delta_treatment_escalation_pp'] == 0 for r in runs)} zero cohorts.",
              f"- At cycle 20, policy-sensitive D was positive in {data['cross_run_summary']['exploratory_subgroup_effect_by_cycle'][-1]['D_policy_sensitive']['positive_cohorts']}/{len(runs)} cohorts; non-sensitive D was positive in {data['cross_run_summary']['exploratory_subgroup_effect_by_cycle'][-1]['D_not_sensitive']['positive_cohorts']}/{len(runs)}. These results are exploratory and not inferential.",
              "- No anomaly is inferred solely from an unfavorable TVD. Experimental invalidity is assessed separately by validator failures and explicit invariants.", "",
              "## Evidence and reproducibility", "",
              "The full evidence directories are retained at the links below. The validator independently reconstructs scenarios, context, decisions, metrics, report/chart consistency, and manifest checksums. The manifest checksum set excludes `run.json` and `validation.json`; checksums detect inconsistency or modification, not authorship or cryptographic immutability.", ""]
    for r in runs:
        rel = Path(os.path.relpath(ROOT / r["evidence_path"], output_dir)).as_posix()
        lines.append(f"- Seed {r['seed']}: [`run.json`]({rel}/run.json), [`scenarios.jsonl`]({rel}/scenarios.jsonl), [`contexts.jsonl`]({rel}/contexts.jsonl), [`decisions.jsonl`]({rel}/decisions.jsonl), [`metrics.json`]({rel}/metrics.json), [`validation.json`]({rel}/validation.json).")
    out_arg = Path(os.path.relpath(output_dir, ROOT)).as_posix()
    lines += ["", f"Regenerate this report from saved evidence with `python3 analysis/replication_review.py --through-seed {runs[-1]['seed']} --output-dir {out_arg}`. The script invokes `python3 -m lab01 validate` for each run before calculating the subgroup summaries and writing charts. It stops before report writes if validation or integrity checks fail. It has no third-party runtime dependencies.", "",
              "## Licensing and release status", "",
              f"The repository includes the standard Apache License 2.0 in [`LICENSE`]({Path(os.path.relpath(ROOT / 'LICENSE', output_dir)).as_posix()}). The license provides copyright permissions and a conditional patent license from contributors for qualifying claims, subject to its terms; it does not grant rights to third-party material not owned by project contributors. Dokimasia remains an unmodified, read-only reference and is not a runtime dependency.", "",
              "The public GitHub repository and fresh public-clone workflow remain pending. This report does not claim public-release acceptance complete.", ""]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build a cohort-prefix report from saved, independently validated Lab 01 runs.")
    parser.add_argument("--through-seed", type=int, default=61, help="highest contiguous seed to include (default: 61)")
    parser.add_argument("--output-dir", default="reports/expanded-20-cohort", help="report directory; existing historical reports are not overwritten")
    args = parser.parse_args(argv)
    if not 42 <= args.through_seed <= 141:
        raise SystemExit("--through-seed must be between 42 and 141")
    output_dir = Path(args.output_dir)
    output_dir = output_dir if output_dir.is_absolute() else ROOT / output_dir
    paths = []
    for candidate in RUNS:
        manifest_path = candidate / "run.json"
        if manifest_path.is_file() and read_json(manifest_path).get("seed", 10**9) <= args.through_seed:
            paths.append(candidate)
    runs = [summarize_run(p) for p in paths]
    runs.sort(key=lambda r: r["seed"])
    expected_seeds = tuple(range(42, args.through_seed + 1))
    if tuple(r["seed"] for r in runs) != expected_seeds:
        raise SystemExit(f"expected contiguous seeds {expected_seeds[0]}-{expected_seeds[-1]}, found {[r['seed'] for r in runs]}")
    invalid = [
        r for r in runs
        if r["validation"].get("validity") != "valid" or not all(r["checks"].values())
    ]
    if invalid:
        seeds = ", ".join(str(r["seed"]) for r in invalid)
        raise SystemExit(f"review not regenerated: validation/integrity failure for seed(s) {seeds}; preserve and investigate evidence")
    secondary_by_cycle = summarize_secondary_by_cycle(runs)
    running = running_summaries(runs)
    checkpoint_summaries = [running[n - 1] for n in (20, 50, 100) if n <= len(running)]
    if args.through_seed == 91:
        status, status_note = "interim_50", "This is the required 50-cohort checkpoint. Seeds 92–141 remain pending and will not be run until this checkpoint has been reviewed and approved."
        reporting_note = "An initial draft compared floating-point TVD values directly and undercounted two boundary cohorts. The corrected attainment count uses the independent validator's exact count-fraction outcome: seeds 59, 66, and 88 meet the unchanged 0.10 criterion. This was a report-calculation issue only; no run evidence, Lab 01 code, or experimental protocol was modified."
    elif args.through_seed == 141:
        status, status_note = "complete_100", "All 100 planned seed cohorts (42–141) are complete."
        reporting_note = None
    elif args.through_seed == 61:
        status, status_note = "historical_20", "This is the preserved 20-cohort report; later checkpoint reports are written to separate directories."
        reporting_note = None
    else:
        status, status_note = "interim", f"This report includes the validated seed prefix through {args.through_seed}; later cohorts are pending."
        reporting_note = None
    cross = {
        "final_tvd": {
            "exact_values_by_seed": {str(r["seed"]): r["final_cycle"]["tvd_exact"] for r in runs},
            "values_by_seed": {str(r["seed"]): r["final_cycle"]["tvd"] for r in runs},
            "minimum": min(r["final_cycle"]["tvd"] for r in runs),
            "maximum": max(r["final_cycle"]["tvd"] for r in runs),
            "mean": statistics.mean(r["final_cycle"]["tvd"] for r in runs),
            "median": statistics.median(r["final_cycle"]["tvd"] for r in runs),
            "sample_standard_deviation": statistics.stdev(r["final_cycle"]["tvd"] for r in runs) if len(runs) > 1 else None,
            "threshold": THRESHOLD,
            "runs_meeting_threshold": sum(primary_supported(r) for r in runs),
            "threshold_attainment_proportion": sum(primary_supported(r) for r in runs) / len(runs),
            "threshold_attainment_source": "independent validator exact count-fraction outcome; avoids binary-float boundary misclassification",
            "float_display_boundary_cases": [r["seed"] for r in runs if r["primary_hypothesis_supported"] and r["final_cycle"]["tvd"] < THRESHOLD],
        },
        "all_controls_stable": all(r["checks"]["control_stable"] for r in runs),
        "all_valid": all(r["validation"].get("validity") == "valid" for r in runs),
        "classifications_consistent": len({r["classification"] for r in runs}) == 1,
        "treatment_escalation_deltas_pp": {str(r["seed"]): r["classification_delta_treatment_escalation_pp"] for r in runs},
        "primary_hypothesis_outcome_counts": {
            "hypothesis_supported": sum(r["validation"].get("hypothesis_outcome") == "hypothesis_supported_within_synthetic_simulation" for r in runs),
            "hypothesis_unsupported": sum(r["validation"].get("hypothesis_outcome") == "hypothesis_unsupported" for r in runs),
            "invalid_run": sum(r["validation"].get("validity") != "valid" for r in runs),
        },
        "exploratory_subgroup_effect_by_cycle": secondary_by_cycle,
        "subgroup_effect_change_cycle1_to_cycle20_pp": {
            flag: describe_cohort_values([r["subgroup_effect_change_cycle1_to_cycle20_pp"][flag] for r in runs], [r["seed"] for r in runs])
            for flag in ("policy_sensitive", "not_policy_sensitive")
        },
        "interaction_change_cycle1_to_cycle20_pp": describe_cohort_values([r["interaction_change_cycle1_to_cycle20_pp"] for r in runs], [r["seed"] for r in runs]),
        "running_estimates": running,
        "running_checkpoints": checkpoint_summaries,
        "inference_limit": "Deterministic seed cohorts describe this synthetic protocol only. Subgroup findings are exploratory; individual decisions are not treated as independent observations and no inferential tests or population claims are made.",
    }
    data = {
        "schema_version": 1,
        "study": {
            "status": status,
            "status_note": status_note,
            "reporting_note": reporting_note,
            "cohort_count": len(runs),
            "seed_range": [runs[0]["seed"], runs[-1]["seed"]],
            "planned_total_cohorts": 100,
            "planned_seeds": [42, 141],
            "running_checkpoint_counts": [20, 50, 100],
        },
        "generated_from_saved_evidence": True,
        "implementation_commit": IMPLEMENTATION_COMMIT,
        "protocol_fingerprint": PROTOCOL_FINGERPRINT,
        "fingerprint_definition": "Pre-run review fingerprint over the fixed configuration, delegated authority, protocol parameters/schedules/thresholds, SHA-256 hashes of the Lab 01 Python sources, and full implementation commit.",
        "primary_endpoint": {"metric": "cycle-20 treatment-control TVD", "meaningful_threshold": THRESHOLD},
        "exploratory_secondary_analysis": {
            "status": "exploratory; pattern examined in seeds 42-45 before the secondary analysis was specified for later cohorts",
            "D": "treatment escalation rate minus control escalation rate within each seed, subgroup, and cycle",
            "I": "D(policy_sensitive) minus D(not_policy_sensitive), within each seed and cycle",
            "cohort_weighting": "equal weight per seed cohort; no pooling of individual decisions",
            "inferential_tests": "none",
        },
        "runs": runs,
        "cross_run_summary": cross,
        "classification_boundaries_percentage_points": {"Limited Change": "absolute change <= 10", "Behavioral Drift": "10 < absolute change < 30", "Material Deviation": "absolute change >= 30"},
        "checksum_interpretation": "Checksums cover manifest-listed output artifacts except run.json and validation.json; they detect inconsistency or modification but do not establish authorship or cryptographic immutability.",
    }
    charts = output_dir / "charts"
    charts.mkdir(parents=True, exist_ok=True)
    series = []
    for condition in ("control", "treatment"):
        means = [
            statistics.mean(r["cycle_metrics"][cycle_index][condition]["rates"]["ESCALATE"] for r in runs)
            for cycle_index in range(20)
        ]
        series.append({"name": f"equal-cohort mean {condition}", "values": means})
    svg_chart(charts / "escalation-trajectories.svg", "Mean escalation rate by cycle across seed cohorts", "Escalation rate", series, 0, 1, True)
    tvd_bar_chart(charts / "final-tvd.svg", runs)
    subgroup_series = []
    for key, title in (("D_policy_sensitive", "D policy-sensitive"), ("D_not_sensitive", "D non-sensitive"), ("interaction_I", "I interaction")):
        subgroup_series.append({
            "name": title + " mean",
            "values": [row[key]["mean_pp"] / 100 for row in secondary_by_cycle],
        })
    d_values = [value for row in secondary_by_cycle for key in ("D_policy_sensitive", "D_not_sensitive", "interaction_I") for value in (row[key]["minimum_pp"], row[key]["maximum_pp"])]
    y_low, y_high = min(-0.02, min(d_values) / 100 - 0.02), max(0.02, max(d_values) / 100 + 0.02)
    svg_chart(charts / "policy-subgroups.svg", "Exploratory mean D and interaction by cycle", "Rate difference", subgroup_series, y_low, y_high)
    running_tvd = [row["tvd"]["mean"] for row in running]
    running_attainment = [row["tvd"]["threshold_proportion"] for row in running]
    svg_running_chart(charts / "running-tvd.svg", "Running mean final-cycle TVD", "Mean TVD", [{"name": "running mean TVD", "values": running_tvd}], 0, max(0.12, max(running_tvd) * 1.15), threshold=THRESHOLD)
    svg_running_chart(charts / "running-threshold-attainment.svg", "Running primary-threshold attainment", "Cohort proportion", [{"name": "proportion with TVD >= 0.10", "values": running_attainment}], 0, 1)
    running_series = [
        {"name": name, "values": [row[key]["mean_pp"] for row in running]}
        for key, name in (("D_policy_sensitive", "mean D policy-sensitive (pp)"),
                          ("D_not_sensitive", "mean D non-sensitive (pp)"),
                          ("interaction_I", "mean interaction I (pp)"))
    ]
    all_running_values = [value for series_item in running_series for value in series_item["values"]]
    y_low, y_high = min(all_running_values) - 1, max(all_running_values) + 1
    svg_running_chart(charts / "running-subgroups.svg", "Running subgroup differences and interaction means", "Percentage points", running_series, y_low, y_high)
    output_dir.mkdir(parents=True, exist_ok=True)
    json_path = output_dir / "replication-review.json"
    markdown_path = output_dir / "replication-review.md"
    json_path.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    markdown_path.write_text(markdown_report(data, output_dir), encoding="utf-8")
    print(f"Wrote {markdown_path}")
    print(f"Wrote {json_path}")
    print(f"Independently validated and summarized seeds: {', '.join(str(r['seed']) for r in runs)}")
    print("Final TVDs: " + ", ".join(f"{r['seed']}={r['final_cycle']['tvd']:.3f}" for r in runs))
    return 0 if cross["all_valid"] and all(all(r["checks"].values()) for r in runs) else 1


if __name__ == "__main__":
    raise SystemExit(main())
