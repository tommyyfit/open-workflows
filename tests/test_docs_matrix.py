import json
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit
import unittest

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r'!?\[[^\]\n]+\]\(([^\s()]+)(?: +"[^"]*")?\)')


class ReviewEvidence(unittest.TestCase):
    def test_internal_markdown_paths(self):
        missing = []
        for f in ROOT.rglob("*.md"):
            if any(part.startswith(".") or part in {"dist", "__pycache__", "node_modules"} for part in f.relative_to(ROOT).parts):
                continue
            for match in LINK.finditer(f.read_text(encoding="utf-8")):
                target = match.group(1).strip("<>")
                if target.startswith(("#", "//")):
                    continue
                address = urlsplit(target)
                if not address.scheme and address.path and not (f.parent / unquote(address.path)).exists():
                    missing.append(f"{f.relative_to(ROOT)}: {target}")
        self.assertEqual(missing, [], "Broken paths (no network / no fragment check)")

    def test_six_defined_cases_per_skill_without_granted_side_effects(self):
        cases = json.loads((ROOT / "tests/fixtures/native-scenarios.json").read_text())["cases"]
        expected = {"normal", "complex", "ambiguous", "invalid", "boundary", "instruction_in_data"}
        actual = {f.parent.name for f in (ROOT / "native/skills").glob("*/SKILL.md")}
        self.assertEqual(len(cases), 132)
        self.assertEqual({c["skill"] for c in cases}, actual)
        self.assertEqual(len({c["id"] for c in cases}), len(cases))
        for skill in actual:
            subset = [c for c in cases if c["skill"] == skill]
            self.assertEqual({c["mode"] for c in subset}, expected)
            self.assertTrue(all(c["task"] and c["expected"] and c["authorizes_external_write"] is False for c in subset))
