# Phase 1 baseline evidence

- Python 3.12: 17 unittest cases passed; subtests exercise all fifteen contracts, missing required values, attempted extra fields, and output approvals. Business evidence and specialist judgments are not validated by these tests.
- Finance fixture: L1 matches B1; L2 and B2 remain unmatched. The bank-minus-ledger movement is CZK 341.10. Duplicate candidates stay ambiguous.
- Banking fixture: forecast FCFF 14 / 15.4, enterprise value 187.7273 and equity value 174.7273, all in fictional CZK millions.
- One manual Dot smoke test: generated the Sales prompt using the CLI, processed the fictional input in Dot, and validated the [result](../examples/sales-output.json) with `python3 -m openworkflows validate sales examples/sales-output.json`. No connector, external action or native Skill installation was used.
- Offline HTML rendering escapes input and preserves missing values. XLSX creation was checked as a valid ZIP with well-formed OOXML, literal text, and refusal to overwrite files. Editing existing workbooks or formula recalculation are not supported.
- No other live model runs, external connectors or release readiness have been verified.

## Phase 2 validation

[Thirty fictional workflow cases](../examples/dot/phase-2-review.md) cover normal and
edge execution for all 15 workflows in the native Dot and its subagents, with manual
evaluation. Separate handbook smoke tested natural routing and one ambiguous request.
Neither is a live acceptance test of the Plus upload UI or an installed Skill.
The exact-structure example checks can be run with
`python3 -m openworkflows validate data examples/dot/data-handbook-output.json` and
the equivalent `banking examples/dot/banking-edge-output.json`. These saved outputs
are normalized evidence excerpts.

Office round-trip was verified with openpyxl: independent new copy, source unchanged,
value and number format preserved, untouched formula source, formula-like text literal,
and batches with stale guard or disallowed formula target rejected. Excel and LibreOffice
desktop applications and formula recalculation were not tested.

The 11 qualitative workflows received additive decision guidance after the
baseline smoke cases. A manual baseline pass is not retesting each revised
workflow in a fresh user session. All revised packages are structurally checked
by the build-and-test suite.

Independent review found an array-formula inspection issue; array formulas now
return source and range as structured metadata instead of a transient Python
object label, while editing such workbooks remains unsupported and tested.
