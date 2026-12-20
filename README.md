# OpenWorkflows

Run a professional AI workflow without locking your inputs, prompts or output contract to one model. Start with a fictional example, inspect the evidence and keep actions under human control.

**Development baseline, not a release.** Fifteen original workflows are available as guided prompts. Finance and Banking also include local, deterministic computation; Data generates a static data snapshot and Office creates a new values-only workbook. There is no automatic Skill installation, account connection or scheduling.

```sh
python3 -m openworkflows list
python3 -m openworkflows prompt sales skills/sales/example.json > sales-prompt.txt
python3 -m openworkflows analyze finance skills/finance/example.json
python3 -m openworkflows analyze banking skills/banking/example.json
python3 -m openworkflows render data skills/data/example.json snapshot.html
python3 -m openworkflows render office skills/office/example.json sample.xlsx
python3 -m unittest discover -s tests -v
```

Python 3.10+; no third-party runtime dependencies. [Use in ChatGPT](adapters/chatgpt/README.md), [see coverage](docs/project-status.json), [inspect pinned sources](docs/SOURCE_INVENTORY.md), [read the licensing decisions](docs/LICENSING.md) and [contribute a fixture](CONTRIBUTING.md).

- [Evidence-led call preparation](skills/sales/README.md)
- [Launch campaign decision brief](skills/marketing/README.md)
- [Ledger and bank reconciliation](skills/finance/README.md)
- [Evidence-linked contract review](skills/legal/README.md)
- [Employment offer and approval checklist](skills/hr/README.md)
- [Evidence-based ticket triage](skills/support/README.md)
- [Operational runbook builder](skills/operations/README.md)
- [Testable product specification](skills/product/README.md)
- [Decision-ready dashboard design](skills/data/README.md)
- [Accessibility review with evidence](skills/design/README.md)
- [Defensive service incident review](skills/engineering/README.md)
- [Invoice follow-up drafting](skills/small-business/README.md)
- [Unlevered discounted cash flow modeling](skills/banking/README.md)
- [IP demand letter for counsel review](skills/law/README.md)
- [Workbook change and validation plan](skills/office/README.md)

Independent project. Not affiliated with Anthropic, OpenAI or any other provider. Financial and legal work is for informed human review, never automated advice or execution.

## ChatGPT Dots and optional Skills

**[Download the ready-to-attach Markdown handbook](https://raw.githubusercontent.com/tommyyfit/open-workflows/main/adapters/chatgpt/OpenWorkflows-Dots.md)** or [view it on GitHub](adapters/chatgpt/OpenWorkflows-Dots.md). Save the raw file and attach it in your Dot conversation. No build or Actions download is needed.

See the [installation and usage guide](adapters/chatgpt/README.md#phase-2--chatgpt-dots).
ChatGPT Dots uses a reusable attachment; it does not depend on native Skills,
a server, MCP or an API key. Optional native Skills are instruction-only archive
candidates for eligible accounts; actual installation has not been verified.

Phase 2 local additions: HTML data coverage cards and numeric summaries, stricter
DCF input handling, faster reconciliation for distinct amounts, and optional
bounded .xlsx inspection/copy editing. No recalculation or external actions.

To chart a known time series, set `dataset.series` to an object with distinct
`dateColumn` and `valueColumn` names. Dates must be unique ISO dates and values
numeric or null. No implicit date discovery, aggregation, or interpolation.
See [Office commands](docs/OFFICE_USAGE.md) and [Phase 2 evidence](docs/VERIFICATION.md).
