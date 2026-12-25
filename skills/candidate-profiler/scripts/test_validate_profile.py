#!/usr/bin/env python3
"""Unit tests for validate_profile.py reusing the canonical golden JSON fixture.

Every test loads ../references/candidate-profile.example.json, mutates a fresh
deep copy to introduce one isolated defect, and verifies that the emitted error
code, JSON path, and follow_up_question are precise and actionable for an AI
agent (e.g., candidate-profiler).

Requires only Python 3 standard library.
"""

from __future__ import annotations

import copy
import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from validate_profile import main, starter_template, validate_profile_data, validate_profile_file

GOLDEN_FIXTURE = Path(__file__).resolve().parent.parent / "references" / "candidate-profile.example.json"


def load_golden() -> dict:
    """Load a fresh deep copy of the canonical candidate-profile.example.json fixture."""
    return copy.deepcopy(json.loads(GOLDEN_FIXTURE.read_text(encoding="utf-8")))


class TestValidateProfile(unittest.TestCase):
    def test_golden_fixture_passes_strictly(self) -> None:
        report = validate_profile_file(GOLDEN_FIXTURE)
        self.assertTrue(report["ok"], report["errors"])
        self.assertTrue(report["ready_for_cv_tailor"])
        self.assertEqual(report["error_count"], 0)
        self.assertEqual(report["warning_count"], 0, report["warnings"])
        self.assertEqual(report["stats"]["roles"], 3)
        self.assertEqual(report["stats"]["starls"], 5)  # 2 in ch1 + 1 in ch2 + 1 in role2 + 1 in role3
        self.assertEqual(report["stats"]["education"], 1)
        self.assertEqual(report["stats"]["honors_and_awards"], 1)
        self.assertEqual(report["stats"]["hobbies_and_extracurriculars"], 1)

    def test_deprecated_singular_starl_rejected_with_actionable_prompt(self) -> None:
        profile = load_golden()
        ch0 = profile["experience"][0]["chapters"][0]
        ch0["starl"] = ch0.pop("starls")[0]
        report = validate_profile_data(profile)
        self.assertFalse(report["ok"])
        err = next(e for e in report["errors"] if e["code"] == "DEPRECATED_SINGULAR_STARL")
        self.assertEqual(err["path"], "experience[0].chapters[0].starl")
        self.assertIn("starls", err["follow_up_question"])

    def test_missing_and_incomplete_starl_fields(self) -> None:
        profile = load_golden()
        profile["experience"][0]["chapters"][0]["starls"][1]["learning"] = ""
        report = validate_profile_data(profile)
        warn = next(w for w in report["warnings"] if w["code"] == "INCOMPLETE_STARL")
        self.assertEqual(warn["path"], "experience[0].chapters[0].starls[1]")
        self.assertIn("learning", warn["follow_up_question"])
        self.assertIn("Self-Service Dead-Letter Replay CLI", warn["follow_up_question"])

    def test_tristate_omitted_vs_null_vs_empty_list(self) -> None:
        # 1. Explicit null for all optional sections passes cleanly (already interviewed & skipped)
        profile_nulls = load_golden()
        for key in (
            "education",
            "certifications",
            "honors_and_awards",
            "hobbies_and_extracurriculars",
        ):
            profile_nulls[key] = None
        r_nulls = validate_profile_data(profile_nulls)
        self.assertTrue(r_nulls["ok"])
        self.assertEqual(r_nulls["warning_count"], 0, r_nulls["warnings"])

        # 2. Omitted section triggers SECTION_NOT_INTERVIEWED with null-skip guidance
        profile_omitted = load_golden()
        del profile_omitted["hobbies_and_extracurriculars"]
        del profile_omitted["honors_and_awards"]
        r_omitted = validate_profile_data(profile_omitted)
        omitted_warns = {w["path"]: w for w in r_omitted["warnings"] if w["code"] == "SECTION_NOT_INTERVIEWED"}
        self.assertIn("hobbies_and_extracurriculars", omitted_warns)
        self.assertIn("honors_and_awards", omitted_warns)
        self.assertIn("null", omitted_warns["hobbies_and_extracurriculars"]["follow_up_question"])

        # 3. Empty array [] triggers SECTION_EMPTY_UNCONFIRMED
        profile_empty = load_golden()
        profile_empty["certifications"] = []
        r_empty = validate_profile_data(profile_empty)
        empty_warn = next(w for w in r_empty["warnings"] if w["code"] == "SECTION_EMPTY_UNCONFIRMED")
        self.assertEqual(empty_warn["path"], "certifications")
        self.assertIn("null", empty_warn["follow_up_question"])

    def test_deprecated_earlier_experience_rejected(self) -> None:
        profile = load_golden()
        profile["earlier_experience"] = [{"title": "Intern", "company": "OldCo"}]
        report = validate_profile_data(profile)
        self.assertFalse(report["ok"])
        err = next(e for e in report["errors"] if e["code"] == "DEPRECATED_EARLIER_EXPERIENCE")
        self.assertEqual(err["path"], "earlier_experience")
        self.assertIn("experience[]", err["follow_up_question"])

    def test_granular_education_validation(self) -> None:
        profile = load_golden()
        del profile["education"][0]["field_of_study"]
        profile["education"][0]["thesis_or_focus"] = ""
        profile["education"][0]["coursework"] = []
        profile["education"][0]["honors"] = []
        profile["education"][0]["projects"] = []
        report = validate_profile_data(profile)
        err_paths = {(e["code"], e["path"]) for e in report["errors"]}
        self.assertIn(("MISSING_REQUIRED_FIELD", "education[0].field_of_study"), err_paths)
        warn = next(w for w in report["warnings"] if w["code"] == "INCOMPLETE_EDUCATION")
        self.assertIn("thesis", warn["follow_up_question"].lower())

    def test_invalid_root_missing_file_and_broken_json(self) -> None:
        r_root = validate_profile_data(["not", "an", "object"])
        self.assertFalse(r_root["ok"])
        self.assertEqual(r_root["errors"][0]["code"], "INVALID_ROOT_TYPE")

        with tempfile.TemporaryDirectory() as tmp:
            r_missing = validate_profile_file(Path(tmp) / "nope.json")
            self.assertEqual(r_missing["errors"][0]["code"], "FILE_NOT_FOUND")
            self.assertIn("candidate-profiler", r_missing["errors"][0]["follow_up_question"])

            broken = Path(tmp) / "broken.json"
            broken.write_text("{not valid json", encoding="utf-8")
            r_broken = validate_profile_file(broken)
            self.assertEqual(r_broken["errors"][0]["code"], "INVALID_JSON")

    def test_date_format_and_inverted_range(self) -> None:
        profile = load_golden()
        profile["experience"][1]["start_date"] = "2021"
        profile["experience"][1]["end_date"] = "Fall 2022"
        report = validate_profile_data(profile)
        date_errs = [e for e in report["errors"] if e["code"] == "INVALID_DATE_FORMAT"]
        self.assertEqual(len(date_errs), 2)
        self.assertIn("YYYY-MM", date_errs[0]["follow_up_question"])

        profile2 = load_golden()
        profile2["experience"][1]["start_date"] = "2022-11"
        profile2["experience"][1]["end_date"] = "2022-03"
        report2 = validate_profile_data(profile2)
        self.assertIn("INVERTED_DATE_RANGE", {e["code"] for e in report2["errors"]})

    def test_placeholder_detection_reports_exact_path(self) -> None:
        profile = load_golden()
        profile["basics"]["email"] = "user@example.com"
        profile["experience"][1]["starls"][0]["results"] = "TBD"
        report = validate_profile_data(profile)
        placeholders = {e["path"]: e for e in report["errors"] if e["code"] == "PLACEHOLDER_DETECTED"}
        self.assertIn("basics.email", placeholders)
        self.assertIn("experience[1].starls[0].results", placeholders)

    def test_missing_jurisdiction_warns_with_question(self) -> None:
        profile = load_golden()
        del profile["basics"]["jurisdiction"]
        report = validate_profile_data(profile)
        self.assertTrue(report["ok"])
        warn = next(w for w in report["warnings"] if w["code"] == "MISSING_JURISDICTION")
        self.assertIn("country", warn["follow_up_question"].lower())

    def test_timeline_gap_overlap_and_long_tenure(self) -> None:
        profile_gap = load_golden()
        profile_gap["experience"][1]["end_date"] = "2022-04"
        r_gap = validate_profile_data(profile_gap)
        gap_warn = next(w for w in r_gap["warnings"] if w["code"] == "TIMELINE_GAP")
        self.assertIn("9-month gap", gap_warn["follow_up_question"])

        profile_overlap = load_golden()
        profile_overlap["experience"][1]["end_date"] = "2023-06"
        r_overlap = validate_profile_data(profile_overlap)
        self.assertIn("DATE_OVERLAP", {w["code"] for w in r_overlap["warnings"]})

        profile_long = load_golden()
        profile_long["experience"][1]["start_date"] = "2020-01"
        profile_long["experience"][1]["end_date"] = "2022-12"
        r_long = validate_profile_data(profile_long)
        self.assertIn("LONG_TENURE_UNSPLIT", {w["code"] for w in r_long["warnings"]})

    def test_unquantified_starl_result_and_chapter_bounds(self) -> None:
        profile = load_golden()
        profile["experience"][1]["starls"][0]["results"] = "Made deployments much smoother."
        profile["experience"][1]["starls"][0]["metrics"] = []
        report = validate_profile_data(profile)
        warn = next(w for w in report["warnings"] if w["code"] == "UNQUANTIFIED_RESULT")
        self.assertIn("Automated Error-Budget Canary Rollouts", warn["follow_up_question"])

        profile2 = load_golden()
        profile2["experience"][0]["chapters"][1]["start_date"] = "2022-01"
        report2 = validate_profile_data(profile2)
        self.assertIn("CHAPTER_OUTSIDE_ROLE_DATES", {e["code"] for e in report2["errors"]})

    def test_cli_json_strict_and_template(self) -> None:
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = main(["--template"])
        self.assertEqual(rc, 0)
        self.assertEqual(json.loads(buf.getvalue()), starter_template())

        out = io.StringIO()
        with redirect_stdout(out):
            rc2 = main([str(GOLDEN_FIXTURE), "--json", "--strict"])
        self.assertEqual(rc2, 0)
        payload = json.loads(out.getvalue())
        self.assertTrue(payload["ok"])
        self.assertTrue(payload["ready_for_cv_tailor"])


if __name__ == "__main__":
    unittest.main()
