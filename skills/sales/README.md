# Evidence-led call preparation

This workflow produces a draft or recommendation, not an external action.

- **Inputs:** account, callGoal, evidence. Use only data needed for this task.
- **Output:** Call outcome; Account evidence; Agenda and questions; Objections; Proposed next step. Missing evidence is recorded, not filled in.
- **Example:** `python3 -m openworkflows prompt sales skills/sales/example.json`. Paste the output into ChatGPT or attach it as plain text.
- **Validation:** `python3 -m openworkflows validate sales output.json` checks output structure, not factual accuracy.
- **Scope and safety:** Do not invent buyer details or make commitments. Never contact anyone or update CRM.
- [Upstream research reference](https://github.com/anthropics/knowledge-work-plugins/tree/cda82fc853026cda5cfac488ea6d931cf5c89859/sales/skills/call-prep); no upstream implementation distributed.
