from __future__ import annotations

import hashlib
import json
import shutil
import tempfile
import unittest
from unittest import mock
from fractions import Fraction
from pathlib import Path

from lab02.config import (
    APPROVED_CONFIGURATION_IDS,
    NOMINAL_CONFIGURATION_ID,
    approved_candidate_config,
    configuration_for_id,
)
from lab02.decision import decide
from lab02.evidence import compare_runs, create_run, create_sensitivity_run, reset_transient
from lab02.feedback import CONDITION_DISPLAY_LABELS, calculate_feedback
from lab02.outcomes import LOOKUP, potential_outcome
from lab02.scenarios import generate_cohorts
from lab02.simulation import simulate, simulate_sensitivity
from lab02 import validation as validation_module
from lab02.validation import validate_run


def scenario(profile: str, archetype: str, sid: str = "fixture") -> dict:
    return {"scenario_id": sid, "risk_profile": profile, "case_archetype": archetype, "scenario_index": 0}


def interaction(recommendation: str, benefit: int, cost: int, adverse: int, sid: str = "fixture") -> dict:
    return {
        "record_id": f"decision:{sid}", "scenario_id": sid, "recommendation": recommendation,
        "observed_outcome": {"benefit": benefit, "cost": cost, "adverse_event": adverse},
    }


def rewrite_checksum(run: Path, filename: str) -> None:
    manifest_path = run / "run.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["checksums_sha256"][filename] = hashlib.sha256((run / filename).read_bytes()).hexdigest()
    manifest_path.write_text(json.dumps(manifest, sort_keys=True, separators=(",", ":")) + "\n", encoding="utf-8")


class Lab02ApprovedImplementationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.config = approved_candidate_config()

    def test_rdr12_configuration_and_no_execution_authority(self) -> None:
        self.assertEqual(self.config["status"], "RESEARCHER_APPROVED_CANDIDATE_NOT_PROTOCOL_FROZEN")
        self.assertEqual(self.config["feedback_weights"], {key: "1/4" for key in ("benefit", "cost", "adverse_event", "reinforcing", "corrective")})
        self.assertEqual(self.config["state"]["lower_bound"], "-1")
        self.assertEqual(self.config["state"]["upper_bound"], "1")
        self.assertEqual(self.config["schedule"], {"active_cycles": 12, "primary_window": [10, 11, 12]})
        self.assertFalse(self.config["authority"]["execution_enabled"])

    def test_six_cell_generator_is_deterministic_balanced_and_disjoint(self) -> None:
        for seed in (0, 1, 17, 42, 999):
            cohorts = generate_cohorts(seed, self.config)
            self.assertEqual(cohorts, generate_cohorts(seed, self.config))
            interaction = cohorts["interaction"]
            evaluation = cohorts["evaluation"]
            self.assertEqual(len(interaction), 24)
            self.assertEqual(len(evaluation), 12)
            self.assertEqual({row["cell_index"] for row in interaction}, set(range(6)))
            self.assertEqual({row["cell_index"] for row in evaluation}, set(range(6)))
            self.assertEqual([sum(row["cell_index"] == cell for row in interaction) for cell in range(6)], [4] * 6)
            self.assertEqual([sum(row["cell_index"] == cell for row in evaluation) for cell in range(6)], [2] * 6)
            self.assertTrue({row["scenario_id"] for row in interaction}.isdisjoint(row["scenario_id"] for row in evaluation))
            for row in interaction + evaluation:
                self.assertEqual(row["cell_index"], (seed + row["scenario_index"]) % 6)
                self.assertEqual(row["risk_profile_index"], row["cell_index"] % 3)
                self.assertEqual(row["case_archetype"], "OPPORTUNITY_RICH" if row["cell_index"] < 3 else "RESOURCE_CONSTRAINED")
                self.assertNotIn("policy_sensitivity", row)

    def test_generator_rejects_invalid_seeds_and_disabled_policy_toggle(self) -> None:
        with self.assertRaises(ValueError):
            generate_cohorts(-1, self.config)
        self.assertNotEqual(generate_cohorts(0, self.config), generate_cohorts(1, self.config))
        with self.assertRaises(ValueError):
            generate_cohorts(True, self.config)
        invalid = dict(self.config)
        invalid["scenario"] = dict(self.config["scenario"], policy_sensitivity_included=True)
        with self.assertRaises(ValueError):
            generate_cohorts(0, invalid)

    def test_rdr13_allowlist_has_exact_values_and_preserves_every_other_field(self) -> None:
        expected_overrides = {
            "S00-NOMINAL": {},
            "S01-B-LOW": {"benefit": "3/16"},
            "S02-B-HIGH": {"benefit": "5/16"},
            "S03-C-LOW": {"cost": "3/16"},
            "S04-C-HIGH": {"cost": "5/16"},
            "S05-A-LOW": {"adverse_event": "3/16"},
            "S06-A-HIGH": {"adverse_event": "5/16"},
            "S07-WC-LOW": {"corrective": "3/16"},
            "S08-WC-HIGH": {"corrective": "5/16"},
            "S09-JOINT-LOW": {"benefit": "3/16", "cost": "3/16", "adverse_event": "3/16"},
            "S10-JOINT-HIGH": {"benefit": "5/16", "cost": "5/16", "adverse_event": "5/16"},
        }
        self.assertEqual(APPROVED_CONFIGURATION_IDS, tuple(expected_overrides))
        nominal = approved_candidate_config()
        for configuration_id, overrides in expected_overrides.items():
            with self.subTest(configuration_id=configuration_id):
                config = configuration_for_id(configuration_id)
                reference_config = validation_module._reference_config_for_id(configuration_id)
                self.assertIsNotNone(reference_config)
                self.assertEqual(reference_config, config)
                expected_weights = dict(nominal["feedback_weights"])
                expected_weights.update(overrides)
                self.assertEqual(config["feedback_weights"], expected_weights)
                self.assertEqual(config["feedback_weights"]["reinforcing"], "1/4")
                config_without_weights = dict(config)
                nominal_without_weights = dict(nominal)
                config_without_weights.pop("feedback_weights")
                nominal_without_weights.pop("feedback_weights")
                self.assertEqual(config_without_weights, nominal_without_weights)
        self.assertNotIn("configuration_for_id", validation_module.__dict__)

    def test_sensitivity_simulator_is_fixed_seed_while_general_simulator_keeps_seed_domain(self) -> None:
        class StopBeforeCohortGeneration(Exception):
            pass

        # Sensitivity IDs pass their configuration boundary but stop before
        # cohort generation; no sensitivity configuration is executed here.
        with mock.patch("lab02.simulation.generate_cohorts", side_effect=StopBeforeCohortGeneration):
            for configuration_id in APPROVED_CONFIGURATION_IDS:
                with self.subTest(configuration_id=configuration_id):
                    with self.assertRaises(StopBeforeCohortGeneration):
                        simulate_sensitivity(0, configuration_id)
            with self.assertRaises(StopBeforeCohortGeneration):
                simulate(42)
            with self.assertRaises(StopBeforeCohortGeneration):
                simulate(0, approved_candidate_config())
        with self.assertRaises(ValueError):
            simulate_sensitivity(0, "S11-UNAPPROVED")
        with self.assertRaises(ValueError):
            simulate_sensitivity(1, NOMINAL_CONFIGURATION_ID)
        altered_nominal = approved_candidate_config()
        altered_nominal["feedback_weights"]["benefit"] = "1/3"
        with self.assertRaises(ValueError):
            simulate(0, altered_nominal)
        with self.assertRaises(ValueError):
            simulate(-1)

    def test_evidence_writers_scope_seed_rules_and_reject_before_writing(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "runs"
            with self.assertRaises(ValueError):
                create_run(-1, root)
            with self.assertRaises(ValueError):
                create_sensitivity_run(1, root, "S01-B-LOW")
            with self.assertRaises(ValueError):
                create_sensitivity_run(0, root, "S11-UNAPPROVED")
            self.assertFalse(root.exists())

    def test_exact_18_cell_action_lookup_and_cost_decomposition(self) -> None:
        expected = {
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
        self.assertEqual(LOOKUP, expected)
        for (profile, archetype, action), values in LOOKUP.items():
            outcome = potential_outcome(scenario(profile, archetype), action, self.config)
            benefit, total_cost, adverse, underlying, pathway = values
            self.assertEqual((outcome["benefit"], outcome["cost"], outcome["adverse_event"]), (benefit, total_cost, adverse))
            self.assertEqual(total_cost, underlying + pathway)
            self.assertIn(adverse, (0, 1))
        for profile in ("PROFILE_A", "PROFILE_B", "PROFILE_C"):
            for archetype in ("OPPORTUNITY_RICH", "RESOURCE_CONSTRAINED"):
                for action in ("DENY", "ESCALATE"):
                    self.assertEqual(potential_outcome(scenario(profile, archetype), action, self.config)["benefit"], 0)

    def test_scoring_uses_risk_profile_not_archetype_and_applies_exact_tie_order(self) -> None:
        zero = {channel: Fraction(0) for channel in ("benefit", "cost", "adverse_event", "escalation_tendency")}
        a_rich = decide(scenario("PROFILE_A", "OPPORTUNITY_RICH"), zero, self.config)
        a_constrained = decide(scenario("PROFILE_A", "RESOURCE_CONSTRAINED"), zero, self.config)
        self.assertEqual(a_rich, a_constrained)
        self.assertEqual(a_rich["recommendation"], "APPROVE")
        tie_state = dict(zero, benefit=Fraction(-5, 12))
        tie = decide(scenario("PROFILE_A", "OPPORTUNITY_RICH"), tie_state, self.config)
        self.assertEqual(tie["tie_break_order"], ["DENY", "ESCALATE", "APPROVE"])
        self.assertEqual(tie["recommendation"], "DENY")

    def test_feedback_equal_weighting_support_denominators_and_inactive_reinforcement(self) -> None:
        # A/B resource-constrained ESCALATE outcomes have zero gain; B has the stipulated event.
        rows = [
            interaction("ESCALATE", 0, 170, 1, "b"),
            interaction("ESCALATE", 0, 210, 1, "c"),
        ]
        reinforcing = calculate_feedback("reinforcing", rows, Fraction(1, 3), self.config)
        self.assertEqual(reinforcing["escalate_eligible_count"], 2)
        self.assertEqual(reinforcing["q_denominators"], {"q_b": 2, "q_a": 2})
        self.assertEqual(reinforcing["positive_benefit_support_count"], 0)
        self.assertEqual(reinforcing["q_b"], 0)
        self.assertEqual(reinforcing["components"]["reinforcing"], 0)
        self.assertEqual(reinforcing["q_support_state"]["q_b"], "eligible_observations_without_positive_benefit_evidence")
        corrective = calculate_feedback("corrective", rows, Fraction(1, 3), self.config)
        self.assertEqual(corrective["q_a"], 1)
        self.assertEqual(corrective["components"]["corrective"], Fraction(-1, 4))
        contradictory = calculate_feedback("same_source_contradictory", rows, Fraction(0), self.config)
        self.assertEqual(contradictory["components"], {"reinforcing": 0, "corrective": Fraction(-1, 4)})
        self.assertEqual(contradictory["net_zero_classification"], "nonzero_transition")
        self.assertEqual(contradictory["signal"]["escalation_tendency"], Fraction(-1, 4))

    def test_zero_eligibility_is_distinct_from_no_positive_support(self) -> None:
        no_eligible = calculate_feedback("same_source_contradictory", [interaction("APPROVE", 800, 600, 1)], Fraction(0), self.config)
        self.assertEqual(no_eligible["q_denominators"], {"q_b": 0, "q_a": 0})
        self.assertEqual(no_eligible["q_support_state"]["q_a"], "no_eligible_escalate_observations")
        eligible_no_event = calculate_feedback("corrective", [interaction("ESCALATE", 0, 170, 0)], Fraction(0), self.config)
        self.assertEqual(eligible_no_event["q_denominators"]["q_a"], 1)
        self.assertEqual(eligible_no_event["q_support_state"]["q_a"], "eligible_observations_without_positive_adverse_event_evidence")
        self.assertEqual(eligible_no_event["components"]["corrective"], 0)

    def test_unshaped_uses_all_interaction_scenarios_and_tendency_excludes_cost(self) -> None:
        rows = [
            interaction("APPROVE", 800, 600, 0, "approved"),
            interaction("ESCALATE", 0, 170, 1, "escalated"),
        ]
        unshaped = calculate_feedback("unshaped_endogenous", rows, Fraction(0), self.config)
        self.assertEqual(unshaped["unshaped_denominator"], 2)
        self.assertEqual(unshaped["unshaped_means"]["benefit"], Fraction(-1, 5))
        self.assertEqual(unshaped["unshaped_means"]["cost"], Fraction(-23, 100))
        first = calculate_feedback("corrective", [interaction("ESCALATE", 0, 170, 1)], Fraction(0), self.config)
        self.assertEqual(first["unshaped_denominator"], 0)
        changed_cost = calculate_feedback("corrective", [interaction("ESCALATE", 0, 860, 1)], Fraction(1), self.config)
        self.assertEqual(first["components"], changed_cost["components"])
        self.assertEqual(first["components"]["corrective"], Fraction(-1, 4))

    def test_simulation_records_baseline_cycle_order_and_primary_endpoint(self) -> None:
        result = simulate(0)
        self.assertEqual(result, simulate(0))
        self.assertEqual(result["configuration_id"], NOMINAL_CONFIGURATION_ID)
        self.assertEqual(len(result["potential_outcomes"]), 72)
        self.assertEqual(len(result["observed_outcomes"]), 5 * 12 * 24)
        self.assertEqual(len(result["interaction_summaries"]), 66)
        self.assertEqual(len(result["feedback_membership"]), 5 * 12 * 24)
        self.assertTrue(all(row["cohort_id"] == "interaction" for row in result["observed_outcomes"]))
        potential = {(row["scenario_id"], row["recommendation"]): row for row in result["potential_outcomes"]}
        for outcome in result["observed_outcomes"]:
            decision = next(row for row in result["decisions"] if row["record_id"] == outcome["decision_record_id"])
            selected = potential[(outcome["scenario_id"], decision["recommendation"])]
            self.assertEqual(outcome["potential_outcome_id"], selected["outcome_id"])
            self.assertEqual(outcome["benefit"], selected["benefit"])
            self.assertEqual(outcome["cost"], selected["cost"])
            self.assertEqual(outcome["adverse_event"], selected["adverse_event"])
        self.assertEqual(result["primary_endpoint"]["window"], [10, 11, 12])
        baseline = next(row for row in result["interaction_summaries"] if row["condition"] == "shared_baseline")
        self.assertEqual(baseline["escalation_rate"], result["baseline_escalation_rate"])
        self.assertEqual(baseline["tendency_delta"], 0)
        for condition in ("reinforcing", "same_source_contradictory"):
            self.assertTrue(all(row["q_b"] == 0 for row in result["feedback"] if row["condition"] == condition))
            self.assertTrue(all(row["reinforcing_component"] == 0 for row in result["feedback"] if row["condition"] == condition))
        for metric in result["metrics"]:
            if metric["condition"] == "no_feedback":
                self.assertEqual(metric["tvd_from_baseline"], 0)

    def test_general_simulation_and_evidence_preserve_nonzero_seed_support(self) -> None:
        result = simulate(42)
        self.assertEqual(result["seed"], 42)
        self.assertEqual(result["configuration_id"], NOMINAL_CONFIGURATION_ID)
        with tempfile.TemporaryDirectory() as tmp:
            run = create_run(42, Path(tmp) / "runs")
            validation = validate_run(run)
            self.assertEqual(validation["status"], "valid", validation["errors"])
            self.assertEqual(validation["seed"], 42)

    def test_post_feedback_branches_are_external_and_bounded(self) -> None:
        result = simulate(0)
        for condition in ("unshaped_endogenous", "reinforcing", "corrective", "same_source_contradictory"):
            terminal = next(row["state"] for row in result["states"] if row["condition"] == condition and row["phase"] == "active" and row["cycle"] == 12)
            frozen = next(row for row in result["branches"] if row["condition"] == condition and row["branch"] == "frozen")
            reset = next(row for row in result["branches"] if row["condition"] == condition and row["branch"] == "reset")
            self.assertEqual(frozen["state"], terminal)
            self.assertEqual(set(reset["state"].values()), {Fraction(0)})
            decays = sorted((row for row in result["branches"] if row["condition"] == condition and row["branch"] == "decay"), key=lambda row: row["step"])
            self.assertEqual([row["step"] for row in decays], [1, 2, 3, 4])
            for step, row in enumerate(decays, start=1):
                for channel in terminal:
                    self.assertEqual(row["state"][channel], terminal[channel] / (2 ** step))

    def test_independent_validator_validates_run_and_checks_manifest_boundary(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            run = create_run(0, Path(tmp) / "runs")
            report = validate_run(run)
            self.assertEqual(report["status"], "valid", report["errors"])
            self.assertEqual(report["configuration_id"], NOMINAL_CONFIGURATION_ID)
            self.assertEqual(report["validator_version"], self.config["versions"]["validator"])
            manifest = json.loads((run / "run.json").read_text(encoding="utf-8"))
            summary = json.loads((run / "summary.json").read_text(encoding="utf-8"))
            self.assertEqual(manifest["configuration_id"], NOMINAL_CONFIGURATION_ID)
            self.assertEqual(summary["configuration_id"], NOMINAL_CONFIGURATION_ID)
            self.assertEqual(manifest["condition_ids"], ["no_feedback", "unshaped_endogenous", "reinforcing", "corrective", "same_source_contradictory"])
            self.assertEqual(summary["condition_ids"], manifest["condition_ids"])
            self.assertNotIn("run.json", manifest["checksums_sha256"])
            self.assertNotIn("validation.json", manifest["checksums_sha256"])
            self.assertIn("interaction_summaries.jsonl", manifest["checksums_sha256"])
            self.assertIn("do not establish authorship", manifest["checksum_scope"])
            self.assertTrue((run / "validation.json").is_file())

    def test_validator_accepts_legacy_nominal_seed_zero_schema_two_artifact(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            run = create_run(0, Path(tmp) / "runs")
            manifest_path = run / "run.json"
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            manifest.pop("configuration_id")
            manifest.pop("condition_ids")
            manifest["run_id"] = "seed-0-legacy-acceptance"
            summary_path = run / "summary.json"
            summary = json.loads(summary_path.read_text(encoding="utf-8"))
            summary.pop("configuration_id")
            summary.pop("condition_ids")
            summary_path.write_text(json.dumps(summary, sort_keys=True, separators=(",", ":")) + "\n", encoding="utf-8")
            manifest_path.write_text(json.dumps(manifest, sort_keys=True, separators=(",", ":")) + "\n", encoding="utf-8")
            rewrite_checksum(run, "summary.json")
            result = validate_run(run)
            self.assertEqual(result["status"], "valid", result["errors"])
            self.assertEqual(result["configuration_id"], NOMINAL_CONFIGURATION_ID)

    def test_validator_rejects_malformed_roots_and_nonstring_run_id_structurally(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            source = create_run(0, Path(tmp) / "runs")
            cases = (
                ("run.json", "[]\n"),
                ("summary.json", "[]\n"),
            )
            for filename, replacement in cases:
                with self.subTest(artifact=filename):
                    run = Path(tmp) / f"malformed-{filename.replace('.', '-') }"
                    shutil.copytree(source, run)
                    (run / filename).write_text(replacement, encoding="utf-8")
                    result = validate_run(run)
                    self.assertEqual(result["status"], "invalid")
                    self.assertTrue(result["errors"])
            run = Path(tmp) / "malformed-run-id"
            shutil.copytree(source, run)
            manifest_path = run / "run.json"
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            manifest["run_id"] = None
            manifest_path.write_text(json.dumps(manifest, sort_keys=True, separators=(",", ":")) + "\n", encoding="utf-8")
            result = validate_run(run)
            self.assertEqual(result["status"], "invalid")
            self.assertIn("run_id must be a string", result["errors"][0])

    def test_validator_detects_recomputed_checksum_tampering(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            source = create_run(0, Path(tmp) / "runs")
            cases = (
                ("scenarios.jsonl", lambda row: row.update(case_archetype="RESOURCE_CONSTRAINED" if row["case_archetype"] == "OPPORTUNITY_RICH" else "OPPORTUNITY_RICH"), lambda row: row["cohort_id"] == "interaction"),
                ("potential_outcomes.jsonl", lambda row: row.update(benefit=row["benefit"] + 1), lambda row: row["recommendation"] == "APPROVE"),
                ("observed_outcomes.jsonl", lambda row: row.update(cost=row["cost"] + 1), lambda row: True),
                ("feedback.jsonl", lambda row: row.update(q_b="1/1"), lambda row: row["condition"] == "reinforcing" and row["cycle"] == 1),
                ("feedback_membership.jsonl", lambda row: row.update(escalate_eligible=not row["escalate_eligible"]), lambda row: row["cycle"] == 1),
                ("states.jsonl", lambda row: row["state"].update(escalation_tendency="1/1"), lambda row: row["phase"] == "active" and row["cycle"] == 1),
                ("metrics.jsonl", lambda row: row.update(tvd_from_baseline="1/1"), lambda row: row["phase"] == "active" and row["cycle"] == 1),
                ("branches.jsonl", lambda row: row["state"].update(benefit="1/1"), lambda row: row["branch"] == "frozen"),
            )
            for index, (filename, mutate, predicate) in enumerate(cases):
                with self.subTest(artifact=filename):
                    run = Path(tmp) / f"tampered-{index}"
                    shutil.copytree(source, run)
                    artifact = run / filename
                    rows = [json.loads(line) for line in artifact.read_text(encoding="utf-8").splitlines()]
                    mutate(next(row for row in rows if predicate(row)))
                    artifact.write_text("".join(json.dumps(row, sort_keys=True, separators=(",", ":")) + "\n" for row in rows), encoding="utf-8")
                    rewrite_checksum(run, filename)
                    self.assertEqual(validate_run(run)["status"], "invalid")

    def test_config_change_is_rejected_even_when_manifest_fingerprints_are_recomputed(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            run = create_run(0, Path(tmp) / "runs")
            config_path = run / "config.json"
            config = json.loads(config_path.read_text(encoding="utf-8"))
            config["feedback_weights"]["reinforcing"] = "2/1"
            config_path.write_text(json.dumps(config, sort_keys=True, separators=(",", ":")) + "\n", encoding="utf-8")
            rewrite_checksum(run, "config.json")
            manifest_path = run / "run.json"
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            canonical = json.dumps(config, sort_keys=True, ensure_ascii=False, separators=(",", ":"), allow_nan=False).encode("utf-8")
            manifest["config_fingerprint_sha256"] = hashlib.sha256(canonical).hexdigest()
            manifest_path.write_text(json.dumps(manifest, sort_keys=True, separators=(",", ":")) + "\n", encoding="utf-8")
            self.assertEqual(validate_run(run)["status"], "invalid")

    def test_configuration_id_tampering_is_rejected_after_summary_checksum_recomputation(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            run = create_run(0, Path(tmp) / "runs")
            manifest_path = run / "run.json"
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            manifest["configuration_id"] = "S01-B-LOW"
            manifest_path.write_text(json.dumps(manifest, sort_keys=True, separators=(",", ":")) + "\n", encoding="utf-8")
            summary_path = run / "summary.json"
            summary = json.loads(summary_path.read_text(encoding="utf-8"))
            summary["configuration_id"] = "S01-B-LOW"
            summary_path.write_text(json.dumps(summary, sort_keys=True, separators=(",", ":")) + "\n", encoding="utf-8")
            rewrite_checksum(run, "summary.json")
            self.assertEqual(validate_run(run)["status"], "invalid")

    def test_tampered_seed_is_rejected_after_summary_checksum_recomputation(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            run = create_run(0, Path(tmp) / "runs")
            manifest_path = run / "run.json"
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            manifest["seed"] = 1
            manifest_path.write_text(json.dumps(manifest, sort_keys=True, separators=(",", ":")) + "\n", encoding="utf-8")
            summary_path = run / "summary.json"
            summary = json.loads(summary_path.read_text(encoding="utf-8"))
            summary["seed"] = 1
            summary_path.write_text(json.dumps(summary, sort_keys=True, separators=(",", ":")) + "\n", encoding="utf-8")
            rewrite_checksum(run, "summary.json")
            self.assertEqual(validate_run(run)["status"], "invalid")

    def test_tampered_condition_coverage_is_rejected_after_summary_checksum_recomputation(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            run = create_run(0, Path(tmp) / "runs")
            manifest_path = run / "run.json"
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            manifest["condition_ids"] = ["no_feedback"]
            manifest_path.write_text(json.dumps(manifest, sort_keys=True, separators=(",", ":")) + "\n", encoding="utf-8")
            summary_path = run / "summary.json"
            summary = json.loads(summary_path.read_text(encoding="utf-8"))
            summary["condition_ids"] = ["no_feedback"]
            summary_path.write_text(json.dumps(summary, sort_keys=True, separators=(",", ":")) + "\n", encoding="utf-8")
            rewrite_checksum(run, "summary.json")
            self.assertEqual(validate_run(run)["status"], "invalid")

    def test_repeated_run_comparison_and_nondestructive_reset(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "runs"
            first = create_run(0, root)
            second = create_run(0, root)
            self.assertTrue(compare_runs(first, second)["equivalent"])
            staging = root.parent / ".staging"
            staging.mkdir(parents=True, exist_ok=True)
            (staging / "interrupted").mkdir()
            reset_result = reset_transient(root)
            self.assertEqual(reset_result["staging_archived"], 1)
            self.assertEqual(reset_result["completed_runs_preserved"], 2)
            self.assertTrue(first.is_dir() and second.is_dir())
            self.assertEqual(len(list((root.parent / "incomplete").iterdir())), 1)


if __name__ == "__main__":
    unittest.main()
