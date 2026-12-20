"""Safe, bounded generators. No existing documents are read or modified."""

from html import escape
from io import BytesIO
import math

from .data_summary import summary, time_series
import re
from xml.etree import ElementTree as ET
from zipfile import ZIP_DEFLATED, ZipFile


def validate_table(table):
    if type(table) is not dict:
        raise ValueError("table input must be an object")
    columns, rows = table.get("columns"), table.get("rows")
    if type(columns) is not list or not 1 <= len(columns) <= 40:
        raise ValueError("supply 1–40 column names")
    if any(type(s) is not str or not s.strip() or len(s) > 160 for s in columns) or len(set(columns)) != len(columns):
        raise ValueError("column names must be distinct, nonempty strings")
    if type(rows) is not list or len(rows) > 2000:
        raise ValueError("supply a rows list with at most 2000 entries")
    for row in [columns, *rows]:
        if type(row) is not list or len(row) != len(columns):
            raise ValueError("each row must match the column count")
        for value in row:
            if value is None or type(value) is bool:
                continue
            if type(value) in (int, float) and abs(value) <= 1e15 and math.isfinite(value):
                continue
            if type(value) is str and len(value) <= 2000 and not re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f\ud800-\udfff\ufffe\uffff]", value):
                continue
            raise ValueError("unsupported or oversized table value")
    return columns, rows


def dashboard(payload):
    table = payload["dataset"]
    columns, rows = validate_table(table)
    headers = "".join(f'<th scope="col">{escape(s)}</th>' for s in columns)
    records = "".join("<tr>" + "".join(
        '<td class="missing">Missing</td>' if v is None else f"<td>{escape(str(v))}</td>" for v in row
    ) + "</tr>" for row in rows)
    metrics = "".join(f"<li>{escape(item)}</li>" for item in payload["metrics"] if isinstance(item, str))
    return f"""<!doctype html>
<html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<title>OpenWorkflows analytical dashboard</title>
<style>body{{font:1rem/1.5 system-ui;margin:2rem auto;max-width:70rem;padding:0 1rem;color:#17233a}}h1{{line-height:1.15}}table{{border-collapse:collapse;width:100%}}td,th{{text-align:left;padding:.6rem;border-bottom:1px solid #c0cede;overflow-wrap:anywhere}}th{{background:#ecf4ff}}.wrap{{overflow:auto}}.missing{{color:#5a6270}}.note{{color:#454b55}}.cards{{display:grid;grid-template-columns:repeat(auto-fit,minmax(10rem,1fr));gap:.75rem}}.card{{background:#ecf4ff;padding:1rem;border-radius:.6rem}}dd{{margin:0;font-size:1.55rem;font-weight:700}}.bars{{list-style:none;padding:0}}.bars li{{display:grid;grid-template-columns:minmax(5rem,1fr) 2fr auto;align-items:center;gap:.6rem;padding:.25rem}}.bars svg{{width:100%;height:.65rem}}</style>
<main><p>OPENWORKFLOWS / DATA DASHBOARD</p><h1>{escape(payload["decision"])}</h1>
<p class="note">{len(rows)} supplied rows · missing cells are not zero · data freshness is not inferred.</p>
<h2>Metrics to verify</h2><ul>{metrics or "<li>No text metric definition supplied.</li>"}</ul>
{summary(columns, rows)}
{time_series(table, columns, rows)}
<h2>Supplied records</h2>
{('<div class="wrap"><table><caption>Unaggregated input rows</caption><thead><tr>' + headers + '</tr></thead><tbody>' + records + '</tbody></table></div>') if rows else '<p>No rows supplied.</p>'}
</main></html>
""".encode()


XLSX_NS = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
REL_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"


def spreadsheet(payload):
    table = payload["workbookMap"].get("newTable")
    columns, rows = validate_table(table)
    if any(type(value) is str and not value.strip() for value in columns):
        raise ValueError("blank headers are invalid")
    sheet = ET.Element("worksheet", {"xmlns": XLSX_NS})
    grid = ET.SubElement(sheet, "sheetData")

    def column(number):
        name = ""
        while number:
            number, index = divmod(number - 1, 26)
            name = chr(65 + index) + name
        return name

    for j, values in enumerate([columns, *rows], 1):
        row = ET.SubElement(grid, "row", {"r": str(j)})
        for i, value in enumerate(values, 1):
            if value is None:
                continue
            cell = ET.SubElement(row, "c", {"r": column(i) + str(j)})
            if type(value) is str:
                # Even formula-like input is emitted as literal text, never as an <f> formula.
                cell.set("t", "inlineStr")
                inline = ET.SubElement(cell, "is")
                ET.SubElement(inline, "t", {"{http://www.w3.org/XML/1998/namespace}space":"preserve"}).text = value
            elif type(value) is bool:
                cell.set("t", "b")
                ET.SubElement(cell, "v").text = "1" if value else "0"
            else:
                ET.SubElement(cell, "v").text = str(value)
    package = BytesIO()
    rels = "http://schemas.openxmlformats.org/package/2006/relationships"
    with ZipFile(package, "w", ZIP_DEFLATED) as out:
        out.writestr("[Content_Types].xml", """<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>
  <Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>
</Types>""")
        out.writestr("_rels/.rels", f'<Relationships xmlns="{rels}"><Relationship Id="rId1" Type="{REL_NS}/officeDocument" Target="xl/workbook.xml"/></Relationships>')
        out.writestr("xl/workbook.xml", f'<workbook xmlns="{XLSX_NS}" xmlns:r="{REL_NS}"><sheets><sheet name="OpenWorkflows" sheetId="1" r:id="rId1"/></sheets></workbook>')
        out.writestr("xl/_rels/workbook.xml.rels", f'<Relationships xmlns="{rels}"><Relationship Id="rId1" Type="{REL_NS}/worksheet" Target="worksheets/sheet1.xml"/></Relationships>')
        out.writestr("xl/worksheets/sheet1.xml", ET.tostring(sheet, encoding="utf-8", xml_declaration=True))
    return package.getvalue()


def render_artifact(workflow, payload):
    if workflow == "data":
        return ".html", dashboard(payload)
    if workflow == "office":
        return ".xlsx", spreadsheet(payload)
    raise ValueError("artifact rendering is available for data and office")
