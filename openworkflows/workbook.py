"""Bounded local XLSX inspection and literal editing of simple workbook copies."""
import io
import os
import tempfile
import re
from pathlib import Path
from zipfile import ZipFile, BadZipFile
from xml.etree import ElementTree as ET

MAX_FILE = 8_000_000
MAX_EXPANDED = 24_000_000
CONTENT = re.compile(r"(?:\[Content_Types\]\.xml|_rels/\.rels|docProps/(?:app|core)\.xml|xl/(?:workbook\.xml|_rels/workbook\.xml\.rels|styles\.xml|theme/theme1\.xml|sharedStrings\.xml|worksheets/sheet[1-9][0-9]*\.xml))")
COORD = re.compile(r"[A-Z]{1,3}[1-9][0-9]{0,6}")
UNSAFE_FEATURES = {
    "extLst", "conditionalFormatting", "dataValidations", "drawing", "legacyDrawing",
    "hyperlinks", "oleObjects", "controls", "tableParts", "customSheetViews", "sheetProtection",
    "workbookProtection", "pivotCaches", "externalReferences", "customWorkbookViews",
    "definedName", "smartTags", "webPublishItems", "protectedRanges", "sheetCalcPr",
}

def preload(path, for_edit=False):
    if path.suffix.lower() != ".xlsx":
        raise ValueError("plain .xlsx required")
    with path.open("rb") as stream:
        raw = stream.read(MAX_FILE + 1)
    if len(raw) > MAX_FILE:
        raise ValueError("XLSX exceeds compressed input limit")
    try:
        with ZipFile(io.BytesIO(raw)) as z:
            seen = set()
            entries = z.infolist()
            if not entries or len(entries) > 160 or sum(i.file_size for i in entries) > MAX_EXPANDED:
                raise ValueError("XLSX exceeds package limits")
            for item in entries:
                name = item.filename
                if name in seen or not CONTENT.fullmatch(name) or item.flag_bits & 1:
                    raise ValueError("unsupported, duplicate or encrypted XLSX part")
                seen.add(name)
                content = z.read(item)
                if re.search(rb"<!\s*(?:DOCTYPE|ENTITY)", content, re.I) or b"\x00" in content:
                    raise ValueError("XLSX XML declaration or encoding not supported")
                root = ET.fromstring(content)
                for el in root.iter():
                    tag = el.tag.rsplit("}", 1)[-1]
                    if any(k.rsplit("}", 1)[-1] == "Ignorable" for k in el.attrib) and for_edit:
                        raise ValueError("unsupported XLSX compatibility extensions; inspect without editing")
                    if tag == "Relationship" and (el.get("TargetMode", "").lower() == "external" or ":" in el.get("Target", "") or ".." in el.get("Target", "").split("/")):
                        raise ValueError("external or unsupported XLSX relationships")
                    if for_edit and ((tag in UNSAFE_FEATURES and not (tag == "workbookProtection" and not el.attrib and not len(el)))
                                     or (tag == "f" and el.attrib)):
                        raise ValueError("unsupported workbook feature; inspect without editing")
            if not {"[Content_Types].xml", "_rels/.rels", "xl/workbook.xml"} <= seen:
                raise ValueError("incomplete XLSX container")
    except (BadZipFile, ET.ParseError, RuntimeError) as error:
        raise ValueError("invalid or unsupported XLSX package") from error
    return raw

def load(raw):
    try:
        from openpyxl import load_workbook
    except ImportError as error:
        raise ValueError("optional Office dependency required; install requirements-office.txt") from error
    try:
        return load_workbook(io.BytesIO(raw), data_only=False, keep_links=False, rich_text=True)
    except (KeyError, TypeError, IndexError, OSError, ET.ParseError) as error:
        raise ValueError("workbook structure not supported") from error

def cell_snapshot(cell):
    from datetime import date, datetime, time, timedelta
    from openpyxl.cell.rich_text import CellRichText
    from openpyxl.worksheet.formula import ArrayFormula, DataTableFormula
    value = cell.value
    if isinstance(value, ArrayFormula):
        value = {"type": "array_formula", "expression": value.text, "range": value.ref}
    elif isinstance(value, DataTableFormula):
        value = {"type": "data_table_formula", "range": value.ref,
                 "details": "Source only; not recalculated."}
    elif isinstance(value, (date, datetime, time)):
        value = value.isoformat()
    elif isinstance(value, (CellRichText, timedelta)):
        value = str(value)
    elif type(value) not in (str, int, float, bool, type(None)):
        raise ValueError("unsupported cell type in requested range")
    return {"cell": cell.coordinate, "kind": cell.data_type, "value": value}

def inspect_file(source, sheet=None, bounds=None):
    if (sheet is None) != (bounds is None):
        raise ValueError("sheet and range must be supplied together")
    book = load(preload(source))
    report = {"sheets": [{"name": s.title, "shape": [s.max_row, s.max_column], "visibility": s.sheet_state} for s in book.worksheets],
              "formula_status": "formula source only; not recalculated"}
    if sheet is not None:
        from openpyxl.utils.cell import range_boundaries
        if sheet not in book.sheetnames or not re.fullmatch(r"[A-Z]{1,3}[1-9][0-9]{0,6}:[A-Z]{1,3}[1-9][0-9]{0,6}", bounds):
            raise ValueError("existing sheet and explicit A1:B2-style range required")
        c1, r1, c2, r2 = range_boundaries(bounds)
        if not (1 <= c1 <= c2 <= 16384 and 1 <= r1 <= r2 <= 1048576 and (c2-c1+1)*(r2-r1+1) <= 500):
            raise ValueError("range must contain at most 500 valid cells")
        rows = book[sheet].iter_rows(min_row=r1, max_row=r2, min_col=c1, max_col=c2)
        report["cells"] = [cell_snapshot(c) for row in rows for c in row]
    book.close()
    return report

def edit_copy(source, destination, patches):
    if destination.suffix.lower() != ".xlsx" or destination.resolve() == source.resolve() or destination.exists():
        raise ValueError("supply a distinct new .xlsx output")
    raw = preload(source, for_edit=True)
    book = load(raw)
    if type(patches) is not list or not 1 <= len(patches) <= 100:
        raise ValueError("supply 1–100 edits")
    from openpyxl.cell.cell import MergedCell
    from openpyxl.utils.cell import column_index_from_string, coordinate_to_tuple
    from .artifacts import validate_table
    seen, changes = set(), []
    for patch in patches:
        if type(patch) is not dict or set(patch) != {"sheet", "cell", "expected", "value"}:
            raise ValueError("edit requires sheet, cell, expected and value")
        name, coord = patch["sheet"], patch["cell"]
        if type(name) is not str or name not in book.sheetnames or type(coord) is not str or not COORD.fullmatch(coord):
            raise ValueError("unknown or invalid edit target")
        r, c = coordinate_to_tuple(coord)
        if r > 1048576 or c > 16384 or (name, coord) in seen:
            raise ValueError("invalid or duplicate edit coordinate")
        seen.add((name, coord))
        sheet = book[name]
        row_dim = sheet.row_dimensions.get(r)
        hidden_column = any(
            dim.hidden and (dim.min or column_index_from_string(key)) <= c
            <= (dim.max or column_index_from_string(key))
            for key, dim in sheet.column_dimensions.items()
        )
        cell = sheet[coord]
        if (isinstance(cell, MergedCell) or coord in sheet.merged_cells or cell.data_type in {"f", "e"}
                or sheet.sheet_state != "visible" or (row_dim is not None and row_dim.hidden) or hidden_column):
            raise ValueError("formulas, errors, merged and hidden cells cannot be edited")
        if type(cell.value) is not type(patch["expected"]) or cell.value != patch["expected"]:
            raise ValueError("expected value does not match; no edits were saved")
        value = patch["value"]
        validate_table({"columns": ["value"], "rows": [[value]]})
        if type(value) is str and not value.strip():
            raise ValueError("use null to clear a cell, not an empty string")
        changes.append((cell, value))
    for cell, value in changes:
        cell.value = value
        if type(value) is str:
            cell.data_type = "s"
    out = io.BytesIO()
    book.save(out)
    copy = load(out.getvalue())
    for cell, expected in changes:
        verified = copy[cell.parent.title][cell.coordinate]
        if verified.value != expected or verified.data_type == "f":
            raise ValueError("output readback did not match; no copy saved")
    copy.close()
    book.close()
    # Stage in the output directory so publishing the copy is one no-clobber operation.
    fd, staging = tempfile.mkstemp(prefix=".ow-xlsx-", dir=destination.parent)
    try:
        with os.fdopen(fd, "wb") as file:
            file.write(out.getbuffer())
            file.flush()
            os.fsync(file.fileno())
        os.link(staging, destination)
    finally:
        os.unlink(staging)
    return len(changes)
