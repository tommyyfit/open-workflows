from io import BytesIO
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from xml.etree import ElementTree as ET
from zipfile import ZipFile

from openworkflows.__main__ import ROOT, SKILLS, read_json
from openworkflows.artifacts import XLSX_NS, render_artifact


class Artifacts(unittest.TestCase):
    def test_dashboard_escapes_cells_and_distinguishes_null_from_zero(self):
        exp = read_json(SKILLS / "data/example.json")
        exp["dataset"]["rows"] = [["2026-06-08", "<script>sample</script>", None, 0, False]]
        ext, body = render_artifact("data", exp)
        text = body.decode()
        self.assertEqual(ext, ".html")
        self.assertIn("&lt;script&gt;sample&lt;/script&gt;", text)
        self.assertNotIn("<script>", text)
        self.assertIn('class="missing">Missing</td><td>0</td>', text)

    def test_xlsx_is_a_valid_zip_with_values_not_active_content(self):
        exp = read_json(SKILLS / "office/example.json")
        exp["workbookMap"]["newTable"]["rows"].append(["=1+1", None])
        ext, body = render_artifact("office", exp)
        self.assertEqual(ext, ".xlsx")
        with ZipFile(BytesIO(body)) as package:
            self.assertIsNone(package.testzip())
            self.assertEqual(len(package.namelist()), 5)
            for name in package.namelist():
                ET.fromstring(package.read(name))
            sheet = ET.fromstring(package.read("xl/worksheets/sheet1.xml"))
            self.assertFalse(sheet.findall(".//{"+XLSX_NS+"}f"))
            cell = sheet.find(".//{"+XLSX_NS+"}c[@r='A4']")
            self.assertIsNotNone(cell)
            self.assertEqual(cell.attrib["t"], "inlineStr")
            self.assertIn("=1+1", "".join(cell.itertext()))

    def test_render_wont_overwrite_and_rejects_mismatched_rows(self):
        exp = read_json(SKILLS / "office/example.json")
        exp["workbookMap"]["newTable"]["rows"] = [["too short"]]
        with self.assertRaises(ValueError):
            render_artifact("office", exp)
        with tempfile.TemporaryDirectory() as work:
            output = Path(work) / "existing.xlsx"
            output.write_bytes(b"keep")
            r = subprocess.run([sys.executable, "-m", "openworkflows", "render", "office",
                                "skills/office/example.json", str(output)], cwd=ROOT, capture_output=True)
            self.assertEqual(r.returncode, 2)
            self.assertEqual(output.read_bytes(), b"keep")
