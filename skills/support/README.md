# Evidence-based ticket triage

This workflow produces a draft or recommendation, not an external action.

- **Inputs:** tickets, priorityPolicy. Use only data needed for this task.
- **Output:** Triage queue; Escalations; Missing evidence. Missing evidence is recorded, not filled in.
- **Example:** `python3 -m openworkflows prompt support skills/support/example.json`. Paste the output into ChatGPT or attach it as plain text.
- **Validation:** `python3 -m openworkflows validate support output.json` checks output structure, not factual accuracy.
- **Scope and safety:** Do not send, close or change tickets; do not invent SLAs or disclose personal information.
- [Upstream research reference](https://github.com/anthropics/knowledge-work-plugins/tree/cda82fc853026cda5cfac488ea6d931cf5c89859/customer-support/skills/ticket-triage); no upstream implementation distributed.
