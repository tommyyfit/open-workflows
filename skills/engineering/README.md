# Defensive service incident review

This workflow produces a draft or recommendation, not an external action.

- **Inputs:** incident, observations, serviceContext. Use only data needed for this task.
- **Output:** Incident summary; Evidence timeline; Hypotheses and safe checks; Recovery verification. Missing evidence is recorded, not filled in.
- **Example:** `python3 -m openworkflows prompt engineering skills/engineering/example.json`. Paste the output into ChatGPT or attach it as plain text.
- **Validation:** `python3 -m openworkflows validate engineering output.json` checks output structure, not factual accuracy.
- **Scope and safety:** Never perform production remediation, offensive testing or exploit reproduction; exclude secrets and sensitive logs.
- [Upstream research reference](https://github.com/anthropics/knowledge-work-plugins/tree/cda82fc853026cda5cfac488ea6d931cf5c89859/engineering/skills/incident-response); no upstream implementation distributed.
