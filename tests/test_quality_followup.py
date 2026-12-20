import importlib.util
import io
import json
from pathlib import Path
import shutil
import tempfile
import unittest
from zipfile import ZipFile

from openworkflows.__main__ import SKILLS, read_json
from openworkflows.analysis import dcf
from openworkflows.workbook import edit_copy

ROOT = Path(__file__).resolve().parents[1]


class DCFContract(unittest.TestCase):
    def setUp(self):
        self.payload = read_json(SKILLS / "banking/example.json")

    def test_legacy_cli_tax_override_is_explicit(self):
        forecast = self.payload["forecasts"][0]
        self.assertIn("taxRate", forecast)
        forecast["cashTaxes"] = 0
        self.assertTrue(any("cash taxes override supplied tax rates" in x for x in dcf(self.payload)["limitations"]))
        forecast.pop("cashTaxes")
        forecast.pop("taxRate")
        with self.assertRaises(ValueError):
            dcf(self.payload)

    def test_validates_even_an_incomplete_equity_bridge(self):
        self.payload["model"].pop("debt")
        self.assertIsNone(dcf(self.payload)["equity_value"])
        self.payload["model"]["cash"] = -1
        with self.assertRaisesRegex(ValueError, "nonnegative"):
            dcf(self.payload)


@unittest.skipUnless(importlib.util.find_spec("openpyxl"), "optional Office dependency unavailable")
class WorkbookHiddenTargets(unittest.TestCase):
    def test_hidden_row_and_entire_column_group_are_protected(self):
        from openpyxl import Workbook
        with tempfile.TemporaryDirectory() as work:
            folder = Path(work)
            book = Workbook()
            sheet = book.active
            sheet["B3"] = 4
            sheet["D2"] = 6
            sheet.row_dimensions[3].hidden = True
            sheet.column_dimensions.group("C", "E", hidden=True)
            source, out = folder / "source.xlsx", folder / "out.xlsx"
            book.save(source)
            original = source.read_bytes()
            for cell, old in [("B3", 4), ("D2", 6)]:
                with self.subTest(cell=cell), self.assertRaisesRegex(ValueError, "hidden"):
                    edit_copy(source, out, [{"sheet": sheet.title, "cell": cell, "expected": old, "value": 9}])
                self.assertFalse(out.exists())
                self.assertEqual(source.read_bytes(), original)


@unittest.skipUnless(importlib.util.find_spec("yaml"), "optional packaging tool unavailable")
class PackageSafety(unittest.TestCase):
    def safe_package(self, source, selected=None):
        from scripts.build_portable_plugin import package
        return package(source, "0.3.0", selected=selected)

    def test_unknown_text_resource_and_changed_resource_fail_closed(self):
        with tempfile.TemporaryDirectory() as work:
            source = Path(work) / "native"
            shutil.copytree(ROOT / "native", source)
            scratch = source / "skills/sales/references/scratch.md"
            scratch.write_text("Synthetic local note.", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "reviewed file list"):
                self.safe_package(source)
            scratch.unlink()
            target = source / "skills/sales/SKILL.md"
            target.write_bytes(target.read_bytes() + b"\n")
            with self.assertRaisesRegex(ValueError, "digest changed"):
                self.safe_package(source)

    def test_standalone_manifest_matches_content_and_no_mcp_configuration(self):
        with ZipFile(io.BytesIO(self.safe_package(ROOT / "native", "sales"))) as archive:
            names = archive.namelist()
            assert archive.testzip() is None
            self.assertFalse(any("mcp.json" in name for name in names))
            manifest = json.loads(archive.read("openworkflows-sales/plugin.json"))
            view = manifest["extensions"]["com.openai"]["interface"]
            self.assertIn("Sales", view["defaultPrompt"])
            self.assertNotIn("Fifteen", view["longDescription"])
            self.assertEqual(len([s for s in names if "/upstream-licenses/" in s]), 4)
            self.assertEqual([s for s in names if s.endswith("/SKILL.md")], ["openworkflows-sales/skills/sales/SKILL.md"])
