# Checkpoint evidence

- Python 3.12: 17 unittest cases passed; subtests exercise all fifteen contracts, missing required values, attempted extra fields, and output approvals. Business evidence and specialist judgments are not validated by these tests.
- Finance fixture: L1 matches B1; L2 and B2 remain unmatched. The bank-minus-ledger movement is CZK 341.10. Duplicate candidates stay ambiguous.
- Banking fixture: forecast FCFF 14 / 15.4, enterprise value 187.7273 and equity value 174.7273, all in fictional CZK millions.
- One manual Dot smoke test: generated the Sales prompt using the CLI, processed the fictional input in Dot, and validated the [result](../examples/sales-output.json) with `python3 -m openworkflows validate sales examples/sales-output.json`. No connector, external action or native Skill installation was used.
- Offline HTML rendering escapes input and preserves missing values. XLSX creation was checked as a valid ZIP with well-formed OOXML, literal text, and refusal to overwrite files. Editing existing workbooks or formula recalculation are not supported.
- No other live model runs, external connectors or release readiness have been verified.
