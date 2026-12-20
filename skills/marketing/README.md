# Launch campaign decision brief

This workflow produces a draft or recommendation, not an external action.

- **Inputs:** offer, audience, constraints, signals. Use only data needed for this task.
- **Output:** Audience and proof; Channel and budget; Launch calendar; Measurement; Approval checklist. Missing evidence is recorded, not filled in.
- **Example:** `python3 -m openworkflows prompt marketing skills/marketing/example.json`. Paste the output into ChatGPT or attach it as plain text.
- **Validation:** `python3 -m openworkflows validate marketing output.json` checks output structure, not factual accuracy.
- **Scope and safety:** Do not spend, publish or assert consent or experimental results.
- [Upstream research reference](https://github.com/anthropics/knowledge-work-plugins/tree/cda82fc853026cda5cfac488ea6d931cf5c89859/marketing/skills/campaign-plan); no upstream implementation distributed.
