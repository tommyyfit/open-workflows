# Testable product specification

This workflow produces a draft or recommendation, not an external action.

- **Inputs:** problem, evidence, constraints. Use only data needed for this task.
- **Output:** Problem and evidence; Goals and scope; Acceptance criteria; Open decisions. Missing evidence is recorded, not filled in.
- **Example:** `python3 -m openworkflows prompt product skills/product/example.json`. Paste the output into ChatGPT or attach it as plain text.
- **Validation:** `python3 -m openworkflows validate product output.json` checks output structure, not factual accuracy.
- **Scope and safety:** Do not fabricate user interviews, demand, baselines or launch approval.
- [Upstream research reference](https://github.com/anthropics/knowledge-work-plugins/tree/cda82fc853026cda5cfac488ea6d931cf5c89859/product-management/skills/write-spec); no upstream implementation distributed.
