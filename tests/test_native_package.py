import importlib.util
import io
import json
from pathlib import Path
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
UPSTREAM_SKILLS = set("sales marketing finance legal hr support operations product data design engineering small-business banking law office".split())
NEW_SKILLS = set("citation-audit commitment-ledger dataset-reconciliation project-handoff revision-diff research-visuals motion-graphics".split())
SKILLS = UPSTREAM_SKILLS | NEW_SKILLS


@unittest.skipUnless(importlib.util.find_spec("yaml"), "optional packaging tool not installed")
class NativeIntegrationTests(unittest.TestCase):
    def pack(self, selected=None):
        from scripts.build_portable_plugin import package
        return package(ROOT / "native", "0.5.0", selected=selected)

    def test_native_suite_matches_source_paths_and_contains_no_demo(self):
        data = self.pack()
        self.assertEqual(data, self.pack())
        with ZipFile(io.BytesIO(data)) as z:
            self.assertIsNone(z.testzip())
            self.assertEqual({p.split("/")[2] for p in z.namelist() if p.endswith("/SKILL.md")}, SKILLS)
            self.assertIn("openworkflows/plugin.json", z.namelist())
            self.assertIn("openworkflows/LICENSE", z.namelist())
            self.assertFalse(any("example.json" in p or p.endswith((".py", ".xsd", "mcp.json")) for p in z.namelist()))
            for slug in UPSTREAM_SKILLS:
                note = z.read(f"openworkflows/skills/{slug}/references/upstream-methodology.md").decode()
                self.assertIn("Apache-2.0", note)
                self.assertIn("/blob/", note)
                self.assertGreater(len(note), 1000)
                self.assertNotIn("take it through the connector", note)
                self.assertNotIn("recalc.py", note)
                self.assertNotIn("send the reminder via PayPal", note)

    def test_six_new_individual_packages_include_original_example(self):
        for slug in sorted(NEW_SKILLS):
            with self.subTest(slug=slug), ZipFile(io.BytesIO(self.pack(slug))) as archive:
                self.assertIsNone(archive.testzip())
                prefix = f"openworkflows-{slug}/skills/{slug}/"
                self.assertEqual([x for x in archive.namelist() if x.endswith("/SKILL.md")],
                                 [prefix + "SKILL.md"])
                self.assertIn(b"Fictional input", archive.read(prefix + "references/worked-example.md"))
                self.assertNotIn(prefix + "references/upstream-methodology.md", archive.namelist())

    def test_individual_package_uses_same_skill_source(self):
        with ZipFile(io.BytesIO(self.pack("finance"))) as z:
            self.assertEqual([p for p in z.namelist() if p.endswith("/SKILL.md")],
                             ["openworkflows-finance/skills/finance/SKILL.md"])
            f = z.read("openworkflows-finance/skills/finance/SKILL.md")
            self.assertEqual(f, (ROOT / "native/skills/finance/SKILL.md").read_bytes())
            self.assertIn(b"reconcile_transactions", f)
        with self.assertRaises(ValueError):
            self.pack("../invalid")

    def test_provenance_matches_native_skills(self):
        records = json.loads((ROOT / "docs/source-provenance.json").read_text())
        self.assertEqual(set(r["skill"] for r in records), UPSTREAM_SKILLS)
        self.assertTrue(all(len(r["sourceBlob"]) == 40 and r["license"] == "Apache-2.0" for r in records))
