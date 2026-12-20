# Workbook change and validation plan

This workflow produces a draft or recommendation, not an external action.

- **Inputs:** task, workbookMap, changeScope. Use only data needed for this task.
- **Output:** Workbook scope; Bounded edits; Formula and fixture checks; Unverified items. Missing evidence is recorded, not filled in.
- **Example:** `python3 -m openworkflows prompt office skills/office/example.json`. Paste the output into ChatGPT or attach it as plain text.
- **Validation:** `python3 -m openworkflows validate office output.json` checks output structure, not factual accuracy.
- **Scope and safety:** Never execute imported macros, commands or external links; do not overwrite originals. Guard against spreadsheet formula injection.
- [Upstream research reference](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/xlsx); no upstream implementation distributed.

**Local artifact:** `python3 -m openworkflows render office skills/office/example.json example.xlsx`. The output is a new file from explicit rows only. No formulas, macros, charting, existing-file edits or recalculation.
