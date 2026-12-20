# Ledger and bank reconciliation

Run the local analysis before asking a model to explain the result.

- **Inputs:** period, ledger, bank, policy. Use only data needed for this task.
- **Output:** Coverage; Matched pairs; Ambiguities and exceptions; Currency controls; Reviewer checks. Missing evidence is recorded, not filled in.
- **Example:** `python3 -m openworkflows prompt finance skills/finance/example.json`. Paste the output into ChatGPT or attach it as plain text.
- **Validation:** `python3 -m openworkflows validate finance output.json` checks output structure, not factual accuracy.
- **Scope and safety:** No postings, payments or inferred balances. No cross-currency or split matching; use redacted row IDs.
- [Upstream research reference](https://github.com/anthropics/knowledge-work-plugins/tree/cda82fc853026cda5cfac488ea6d931cf5c89859/finance/skills/reconciliation); no upstream implementation distributed.
