# office: upstream methodology excerpts

Adapted by OpenWorkflows, 2026-12-20, from [the pinned upstream Skill](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/xlsx/SKILL.md), licensed under Apache-2.0. Omitted host commands, runtime assumptions, illustrative calculations and selected connector-dependent material. References describe methodology, not permissions, code to execute, or facts about the user. The active SKILL.md takes precedence for operational behavior.

# Workbook inspection and verification

This reference retains the upstream distinctions between editable inputs, formula definitions, and calculated results. OpenWorkflows only applies them within the capabilities exposed by the current host.

| Request | Safe output |
| --- | --- |
| Understand a workbook | Read-only inventory of sheets, fields, named inputs, units, and formula-bearing ranges. |
| Create a plain workbook | Values-only output from supplied data. Explain the editable fields. Do not invent business values. |
| Change a few editable inputs | New copy of a supported plain XLSX file. List each target, expected old value and replacement; keep existing formula cells intact. |
| Add spreadsheet logic or change a fidelity-sensitive file | Reviewable change plan unless the available editor can make and verify those exact changes. |

## Baseline and readback

- Treat formula expressions and stored results as separate observations. Read both when the tool supports it. Use any cached-value-only view for inspection, never to save changes. A blank cache is unverified; it is not zero and is not by itself a spreadsheet error.
- Before a supported edit, record the exact input cell addresses, current values, and one or two nearby formulas and formats when available. Leave formulas, layout, and style unchanged outside scope. Flag protected, hidden or merged ranges and unsupported workbook features before touching a copy.
- On readback, verify each approved input and compare the selected adjacent formulas and formats to the baseline. State which checks actually ran. When a verified calculation engine is explicitly available, work on a disposable copy and independently check a small case against known arithmetic. Note unsupported functions, external data dependencies, and any stale or missing results instead of replacing them with plausible numbers.
- If the required validation is unavailable, deliver a change plan or label the specific limits of the requested copy. Never claim the source was sanitized. No upstream scripts, dependency installation, alternate authorizations, or built-in Excel/LibreOffice engine are implied.

## Example: distinguish changed inputs from computed output

Suppose the user supplies a simple workbook with `Inputs!B2` equal to 4, `Inputs!B3` equal to 10, and `Summary!B2` containing a formula that multiplies those inputs. The request authorizes changing only `Inputs!B2` to 7. Check the original value first. Only the copy's input changes. Verify the formula text is still present. The independently expected result is 70; unless an actual engine produced and verified the stored result, report 70 as the expectation and the workbook result as **not recalculated**. If the input is hidden or the precondition is not 4, stop rather than writing to another cell.

## Financial models

Unless the user says otherwise, or the existing file already does something else.

**Color:** blue text (`0,0,255`) for hardcoded inputs and scenario levers · black for formulas ·
green (`0,128,0`) for links to another sheet · red (`255,0,0`) for links to another file ·
yellow fill (`255,255,0`) for key assumptions and cells the user should fill in.

**Numbers:** currency `$#,##0`, with the unit named in the header (`Revenue ($mm)`) · zeros
render as `-`, including in percentages (`$#,##0;($#,##0);-`) · negatives in parentheses ·
percentages `0.0%`, **stored as fractions** (`0.15` renders `15.0%`; storing `15` renders
`1500.0%`) · valuation multiples `0.0x` · years as text (`"2024"`, never `2,024`).

**Structure:** every assumption in its own labeled cell, referenced by the formulas that use it
(`=B5*(1+$B$6)`, never `=B5*1.05`) · formulas consistent across every projection period, since a
lone edited cell mid-row is the commonest silent error · guard denominators that can be zero.
