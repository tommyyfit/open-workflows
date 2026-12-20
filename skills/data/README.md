# Decision-ready dashboard design

This workflow produces a draft or recommendation, not an external action.

- **Inputs:** decision, dataset, metrics. Use only data needed for this task.
- **Output:** Decision and audience; Data validation; Metric dictionary; Dashboard specification. Missing evidence is recorded, not filled in.
- **Example:** `python3 -m openworkflows prompt data skills/data/example.json`. Paste the output into ChatGPT or attach it as plain text.
- **Validation:** `python3 -m openworkflows validate data output.json` checks output structure, not factual accuracy.
- **Scope and safety:** Avoid causal claims from descriptive views; never treat missing as zero or publish private data.
- [Upstream research reference](https://github.com/anthropics/knowledge-work-plugins/tree/cda82fc853026cda5cfac488ea6d931cf5c89859/data/skills/build-dashboard); no upstream implementation distributed.

**Local artifact:** `python3 -m openworkflows render data skills/data/example.json example.html`. The output is a new file from explicit rows only. No links, scripts, live queries or assumed aggregation.
