from copy import deepcopy
from importlib.util import find_spec
from pathlib import Path
import tempfile
import unittest
from zipfile import ZipFile

from openworkflows.__main__ import SKILLS, read_json
from openworkflows.analysis import dcf, reconcile
from openworkflows.artifacts import dashboard
from openworkflows.workbook import edit_copy, inspect_file
from scripts.build_agent_skill import skill_zip
from scripts.build_chatgpt_packages import ROOT, build


class FinanceHardening(unittest.TestCase):
    def setUp(self):
        self.data = read_json(SKILLS / "finance/example.json")

    def test_duplicates_period_reversals_and_currency_remain_distinct(self):
        ref = self.data["bank"][0]
        self.data["bank"] += [dict(ref, id="B3"), dict(ref, id="B4", date="2026-02-01"),
                              dict(ref, id="B5", currency="EUR"), dict(ref, id="B6", amountMinor=-120000),
                              dict(ref, id="B7", amountMinor=60000)]
        report = reconcile(self.data)
        self.assertEqual(report["matches"], [])
        self.assertEqual(report["ambiguous_candidates"], {"L1": ["B1", "B3"]})
        self.assertEqual(report["outside_period"]["bank"], ["B4"])
        self.assertEqual(report["movement_by_currency"]["EUR"]["bank_minor"], 120000)

    def test_boundary_and_large_distinct_amounts(self):
        ledger = [dict(id=f"L{i}", currency="CZK", amountMinor=i, date="2026-01-10") for i in range(1000)]
        bank = [dict(r, id=f"B{i}", date="2026-01-12") for i, r in enumerate(ledger)]
        result = reconcile(dict(self.data, ledger=ledger, bank=bank))
        self.assertEqual(len(result["matches"]), 1000)
        self.assertFalse(result["unmatched_bank"])
        bank[0]["date"] = "2026-01-13"
        self.assertEqual(reconcile(dict(self.data, bank=bank, ledger=ledger))["unmatched_bank"], ["B0"])

    def test_dcf_missing_bridge_and_bad_sensitivity(self):
        case = read_json(SKILLS / "banking/example.json")
        case["model"].pop("debt")
        case["scenarios"].append({"wacc": .02, "growth": .02})
        result = dcf(case)
        self.assertAlmostEqual(result["enterprise_value"], 187.7272727, places=6)
        self.assertIsNone(result["equity_value"])
        self.assertIn("invalid", result["sensitivity"][-1])

    def test_dcf_invalid_year_and_discount_range(self):
        case = read_json(SKILLS / "banking/example.json")
        wrong = deepcopy(case)
        wrong["forecasts"][0]["year"] = 2026.0
        with self.assertRaisesRegex(ValueError, "years"):
            dcf(wrong)
        case["forecasts"] = [dict(case["forecasts"][0], year=2026+i) for i in range(30)]
        case["model"].update(wacc=-.999999999999, growth=-.9999999999999)
        with self.assertRaisesRegex(ValueError, "discount factors"):
            dcf(case)


class DashAndPackages(unittest.TestCase):
    def test_dashboard_coverage_and_no_fake_trend(self):
        body = dashboard({"decision": "What changed?", "dataset":{"columns":["value", "<name>"],
                         "rows":[[0,None],[2,"x"],[2,"x"]]}, "metrics":[]}).decode()
        self.assertIn("5 / 6", body)
        self.assertIn("0 / 2 / 2", body)
        self.assertIn("Exact duplicate rows</dt><dd>1", body)
        self.assertIn("No time trend", body)
        self.assertIn("&lt;name&gt;", body)
        self.assertNotIn("<script", body)

    def test_explicit_daily_chart_never_bridges_missing_date_or_null(self):
        table = {"columns":["day","value"],"rows":[["2026-01-01",0],["2026-01-02",1],
                    ["2026-01-03",None],["2026-01-04",2],["2026-01-06",3]],
                 "series":{"dateColumn":"day","valueColumn":"value"}}
        args = {"decision":"Observe daily value","dataset":table,"metrics":[]}
        text = dashboard(args).decode()
        self.assertEqual(text.count("<circle"), 4)
        self.assertEqual(text.count("<line"), 1)
        table["rows"].append(["2026-01-02", 7])
        with self.assertRaisesRegex(ValueError, "unique"):
            dashboard(args)

    def test_dots_packages_are_reproducible_and_contain_15_workflows(self):
        with tempfile.TemporaryDirectory() as d:
            first, second = Path(d)/"a", Path(d)/"b"
            build(first)
            build(second)
            p, q = first/"OpenWorkflows-Dots.zip", second/"OpenWorkflows-Dots.zip"
            self.assertEqual(p.read_bytes(), q.read_bytes())
            with ZipFile(p) as z:
                self.assertIsNone(z.testzip())
                self.assertEqual(len([s for s in z.namelist() if s.startswith("workflows/")]), 15)
                self.assertIn("approve", z.read("workflows/hr.md").decode().lower())

    def test_tracked_handbook_matches_builder(self):
        tracked = ROOT / "adapters/chatgpt/OpenWorkflows-Dots.md"
        with tempfile.TemporaryDirectory() as work:
            build(Path(work))
            generated = Path(work) / tracked.name
            self.assertEqual(tracked.read_text(encoding="utf-8"), generated.read_text(encoding="utf-8"))

    def test_data_example_aligns_date_and_queue_columns(self):
        dataset = read_json(SKILLS / "data/example.json")["dataset"]
        from datetime import date
        for row in dataset["rows"]:
            record = dict(zip(dataset["columns"], row))
            self.assertEqual(date.fromisoformat(record["date"]).isoformat(), record["date"])
            self.assertIn(record["queue"], {"Help", "Returns"})

    def test_native_archives_match_module_and_keep_original_contract(self):
        from io import BytesIO
        for path in SKILLS.glob("*/workflow.json"):
            with self.subTest(module=path.parent.name):
                slug = path.parent.name
                package = skill_zip(ROOT, slug)
                self.assertEqual(package, skill_zip(ROOT, slug))
                prefix = "openworkflows-" + slug + "/"
                with ZipFile(BytesIO(package)) as z:
                    self.assertIsNone(z.testzip())
                    self.assertEqual(len(z.namelist()), 5)
                    self.assertEqual(z.read(prefix+"references/workflow.json"), path.read_bytes())
                    self.assertIn(f"name: openworkflows-{slug}\n".encode(), z.read(prefix+"SKILL.md"))
        with self.assertRaises(ValueError):
            skill_zip(ROOT, "../finance")


@unittest.skipUnless(find_spec("openpyxl"), "optional Office dependencies unavailable")
class WorkbookTests(unittest.TestCase):
    def setUp(self):
        from openpyxl import Workbook
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.src, self.dst = (Path(self.temp.name) / n for n in ("original.xlsx", "copy.xlsx"))
        book = Workbook()
        sheet = book.active
        sheet.title = "Stock"
        sheet["A1"], sheet["B2"], sheet["B3"] = "item", 4, "=B2+2"
        sheet["B2"].number_format = "0.00"
        sheet.column_dimensions["B"].width = 28
        book.save(self.src)
        self.original = self.src.read_bytes()

    def patch(self, cell, expected, value):
        return dict(sheet="Stock", cell=cell, expected=expected, value=value)

    def test_sheet_ranges_and_literal_copy_preserve_source_style_formula(self):
        from openpyxl import load_workbook
        report = inspect_file(self.src, "Stock", "B2:B3")
        self.assertEqual(report["cells"][1]["value"], "=B2+2")
        self.assertEqual(edit_copy(self.src, self.dst, [self.patch("B2",4,7),self.patch("A1","item","=1+1")]), 2)
        self.assertEqual(self.src.read_bytes(), self.original)
        copy = load_workbook(self.dst)
        self.assertEqual(copy.active["B3"].value, "=B2+2")
        self.assertEqual(copy.active["B2"].number_format, "0.00")
        self.assertEqual(copy.active.column_dimensions["B"].width, 28)
        self.assertEqual(copy.active["A1"].data_type, "s")

    def test_array_formula_inspection_is_structured_and_copy_not_supported(self):
        from openpyxl import load_workbook
        from openpyxl.worksheet.formula import ArrayFormula
        workbook = load_workbook(self.src)
        workbook.active["C1"] = ArrayFormula("C1:C2", "=ROW(B2:B3)")
        workbook.save(self.src)
        details = inspect_file(self.src, "Stock", "C1:C1")["cells"][0]["value"]
        self.assertEqual(details, {"type":"array_formula","range":"C1:C2","expression":"=ROW(B2:B3)"})
        with self.assertRaisesRegex(ValueError, "unsupported workbook feature"):
            edit_copy(self.src,self.dst,[self.patch("B2",4,7)])
        self.assertFalse(self.dst.exists())

    def test_stale_guard_and_formula_edits_never_create_partial_output(self):
        for bad in [self.patch("B2",3,7), self.patch("B3","=B2+2",9)]:
            with self.assertRaises(ValueError):
                edit_copy(self.src,self.dst,[self.patch("A1","item","new"),bad])
            self.assertFalse(self.dst.exists())
            self.assertEqual(self.src.read_bytes(),self.original)
        with self.assertRaises(ValueError):
            edit_copy(self.src,self.src,[self.patch("B2",4,7)])
        with self.assertRaises(ValueError):
            inspect_file(self.src,"Stock","A1:ZZ3000")
