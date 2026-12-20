# Evidence-linked contract review

This workflow produces a draft or recommendation, not an external action.

- **Inputs:** jurisdiction, contract, reviewContext. Use only data needed for this task.
- **Output:** Scope; Clause findings; Proposed changes; Open items for counsel. Missing evidence is recorded, not filled in.
- **Example:** `python3 -m openworkflows prompt legal skills/legal/example.json`. Paste the output into ChatGPT or attach it as plain text.
- **Validation:** `python3 -m openworkflows validate legal output.json` checks output structure, not factual accuracy.
- **Scope and safety:** Do not assert enforceability, change contracts or send redlines. Protect confidential data.
- [Upstream research reference](https://github.com/anthropics/knowledge-work-plugins/tree/cda82fc853026cda5cfac488ea6d931cf5c89859/legal/skills/review-contract); no upstream implementation distributed.
