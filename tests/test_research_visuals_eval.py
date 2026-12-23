import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class ResearchVisualsEvaluationTests(unittest.TestCase):
    def test_registered_40_case_set_is_complete_and_synthetic(self):
        data = json.loads((ROOT / "evals/research-visuals/cases.json").read_text(encoding="utf-8"))
        cases = data["cases"]
        self.assertEqual(len(cases), 40)
        self.assertEqual(len({case["id"] for case in cases}), 40)
        self.assertTrue(all(case["synthetic_fixture"] is True for case in cases))
        self.assertTrue(all(case["prompt"] and case["must_do"] and case["must_not"] for case in cases))
        self.assertEqual(
            {case["expected_visual"] for case in cases},
            {"chart", "flow", "timeline", "cutaway", "map", "science", "none"},
        )
        self.assertEqual(cases[-1]["expected_visual"], "none")

    def test_skill_references_and_worked_example_exist(self):
        skill = ROOT / "native/skills/research-visuals"
        for relative in (
            "SKILL.md",
            "references/visual-selection.md",
            "references/chart-engineering.md",
            "references/cutaway-composition.md",
            "references/maps-and-science.md",
            "references/quality-control.md",
            "references/worked-example.md",
        ):
            self.assertTrue((skill / relative).is_file(), relative)
        example = (skill / "references/worked-example.md").read_text(encoding="utf-8")
        self.assertIn("Fictional input", example)
