# Invoice follow-up drafting

This workflow produces a draft or recommendation, not an external action.

- **Inputs:** invoice, asOfDate, history. Use only data needed for this task.
- **Output:** Invoice evidence; Recommended next step; Drafts for review; Pre-send checks. Missing evidence is recorded, not filled in.
- **Example:** `python3 -m openworkflows prompt small-business skills/small-business/example.json`. Paste the output into ChatGPT or attach it as plain text.
- **Validation:** `python3 -m openworkflows validate small-business output.json` checks output structure, not factual accuracy.
- **Scope and safety:** Do not send, initiate payment or invent bank details, penalties or legal threats.
- [Upstream research reference](https://github.com/anthropics/knowledge-work-plugins/tree/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/invoice-chase); no upstream implementation distributed.
