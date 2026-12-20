# Operational runbook builder

This workflow produces a draft or recommendation, not an external action.

- **Inputs:** observations, processGoal, roles. Use only data needed for this task.
- **Output:** Scope and prerequisites; Procedure; Exceptions and escalation; Review checklist. Missing evidence is recorded, not filled in.
- **Example:** `python3 -m openworkflows prompt operations skills/operations/example.json`. Paste the output into ChatGPT or attach it as plain text.
- **Validation:** `python3 -m openworkflows validate operations output.json` checks output structure, not factual accuracy.
- **Scope and safety:** Do not run the procedure or turn a guess into policy; use role labels.
- [Upstream research reference](https://github.com/anthropics/knowledge-work-plugins/tree/cda82fc853026cda5cfac488ea6d931cf5c89859/operations/skills/process-doc); no upstream implementation distributed.
