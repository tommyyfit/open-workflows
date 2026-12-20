# Accessibility review with evidence

This workflow produces a draft or recommendation, not an external action.

- **Inputs:** surface, observations, standard. Use only data needed for this task.
- **Output:** Scope and limitations; Findings by impact; Remediation and retest. Missing evidence is recorded, not filled in.
- **Example:** `python3 -m openworkflows prompt design skills/design/example.json`. Paste the output into ChatGPT or attach it as plain text.
- **Validation:** `python3 -m openworkflows validate design output.json` checks output structure, not factual accuracy.
- **Scope and safety:** Do not assert conformance from partial checks; don't edit a live surface.
- [Upstream research reference](https://github.com/anthropics/knowledge-work-plugins/tree/cda82fc853026cda5cfac488ea6d931cf5c89859/design/skills/accessibility-review); no upstream implementation distributed.
