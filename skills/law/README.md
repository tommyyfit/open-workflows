# IP demand letter for counsel review

This workflow produces a draft or recommendation, not an external action.

- **Inputs:** jurisdiction, rightsClaim, observations, desiredOutcome. Use only data needed for this task.
- **Output:** Drafting readiness; Evidence gaps; Counsel-review draft or reason to defer; Checklist. Missing evidence is recorded, not filled in.
- **Example:** `python3 -m openworkflows prompt law skills/law/example.json`. Paste the output into ChatGPT or attach it as plain text.
- **Validation:** `python3 -m openworkflows validate law output.json` checks output structure, not factual accuracy.
- **Scope and safety:** Do not determine infringement, invent deadlines or send letters. No unsupported threats, impersonation or bulk notices.
- [Upstream research reference](https://github.com/anthropics/claude-for-legal/tree/4a6c651889c97cc9140580363c73e0eb17379c2b/ip-legal/skills/cease-desist); no upstream implementation distributed.
