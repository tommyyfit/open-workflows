# Unlevered discounted cash flow modeling

Run the local analysis before asking a model to explain the result.

- **Inputs:** model, forecasts, scenarios. Use only data needed for this task.
- **Output:** Assumptions; Cash-flow forecast; Terminal and equity bridge; Sensitivity; Limitations. Missing evidence is recorded, not filled in.
- **Example:** `python3 -m openworkflows prompt banking skills/banking/example.json`. Paste the output into ChatGPT or attach it as plain text.
- **Validation:** `python3 -m openworkflows validate banking output.json` checks output structure, not factual accuracy.
- **Scope and safety:** Illustrative only, not for valuing banks or insurers. No trade advice or execution; withhold unsupported terminal or equity values.
- [Upstream research reference](https://github.com/anthropics/financial-services/tree/18162e3e891fc005e5e44523e392e73a1a202da8/plugins/agent-plugins/model-builder/skills/dcf-model); no upstream implementation distributed.
