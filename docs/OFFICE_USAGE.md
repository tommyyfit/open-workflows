# Local Office: inspect a workbook or edit a new copy

Optional: install pinned dependencies with `python3 -m pip install -r requirements-office.txt`
inside a dedicated virtual environment.

```sh
python3 -m openworkflows office-inspect stock.xlsx
python3 -m openworkflows office-inspect stock.xlsx --sheet Inventory --range A1:B5
python3 -m openworkflows office-edit-copy stock.xlsx changes.json stock-copy.xlsx
```

`changes.json`: `[{"sheet":"Inventory","cell":"B2","expected":4,"value":7}]`.
All expected values are checked, then edits are applied to a new file and read back.
Strings are literal, not formulas. Formulas outside the edit scope are retained as
formulas in supported files, never calculated. No guarantee of byte-identical formatting
for arbitrary files: use simple plain .xlsx only; macros, external links, unsupported
parts and fidelity-sensitive features are rejected for editing. The original is never
opened for writing. The standard-library new-workbook generator remains unchanged.

Editing is limited to simple copies and rejects known unsupported features; the
readback check covers edited cells, not every possible Open XML feature. The output
filesystem must support creating a hard link within the destination folder for
atomic no-overwrite publication. If it does not, use a local supported folder.

Do not treat copy editing as sanitization: it can retain pre-existing ordinary
formula source, although the CLI never executes it. Use a trusted workbook or
an independent appropriate review before opening the copy in a spreadsheet app.
Hidden rows and columns (including column groups) cannot be edited.
