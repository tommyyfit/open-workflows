# Employment offer and approval checklist

This workflow produces a draft or recommendation, not an external action.

- **Inputs:** jurisdiction, employmentTerms, compensation, candidateReference. Use only data needed for this task.
- **Output:** Offer draft; Compensation and contingencies; Open terms; Approval checklist. Missing evidence is recorded, not filled in.
- **Example:** `python3 -m openworkflows prompt hr skills/hr/example.json`. Paste the output into ChatGPT or attach it as plain text.
- **Validation:** `python3 -m openworkflows validate hr output.json` checks output structure, not factual accuracy.
- **Scope and safety:** No candidate ranking or protected traits; no invented benefits, net pay, issuance or signature.
- [Upstream research reference](https://github.com/anthropics/knowledge-work-plugins/tree/cda82fc853026cda5cfac488ea6d931cf5c89859/human-resources/skills/draft-offer); no upstream implementation distributed.
