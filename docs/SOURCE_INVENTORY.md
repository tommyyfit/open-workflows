# Source inventory

Exact pinned directories; each primary skill was reviewed. Recursive trees and relevant parent connector manifests were inventoried. Supporting file bodies were sampled rather than fully reviewed. No source material is shipped.

| Module | Pinned upstream | Scoped files | Independent approach |
|---|---|---:|---|
| sales | [anthropics/knowledge-work-plugins/sales/skills/call-prep](https://github.com/anthropics/knowledge-work-plugins/tree/cda82fc853026cda5cfac488ea6d931cf5c89859/sales/skills/call-prep) · `cda82fc853026cda5cfac488ea6d931cf5c89859` | 1 | guided prompt baseline |
| marketing | [anthropics/knowledge-work-plugins/marketing/skills/campaign-plan](https://github.com/anthropics/knowledge-work-plugins/tree/cda82fc853026cda5cfac488ea6d931cf5c89859/marketing/skills/campaign-plan) · `cda82fc853026cda5cfac488ea6d931cf5c89859` | 1 | guided prompt baseline |
| finance | [anthropics/knowledge-work-plugins/finance/skills/reconciliation](https://github.com/anthropics/knowledge-work-plugins/tree/cda82fc853026cda5cfac488ea6d931cf5c89859/finance/skills/reconciliation) · `cda82fc853026cda5cfac488ea6d931cf5c89859` | 1 | local analysis and prompt baseline |
| legal | [anthropics/knowledge-work-plugins/legal/skills/review-contract](https://github.com/anthropics/knowledge-work-plugins/tree/cda82fc853026cda5cfac488ea6d931cf5c89859/legal/skills/review-contract) · `cda82fc853026cda5cfac488ea6d931cf5c89859` | 1 | guided prompt baseline |
| hr | [anthropics/knowledge-work-plugins/human-resources/skills/draft-offer](https://github.com/anthropics/knowledge-work-plugins/tree/cda82fc853026cda5cfac488ea6d931cf5c89859/human-resources/skills/draft-offer) · `cda82fc853026cda5cfac488ea6d931cf5c89859` | 1 | guided prompt baseline |
| support | [anthropics/knowledge-work-plugins/customer-support/skills/ticket-triage](https://github.com/anthropics/knowledge-work-plugins/tree/cda82fc853026cda5cfac488ea6d931cf5c89859/customer-support/skills/ticket-triage) · `cda82fc853026cda5cfac488ea6d931cf5c89859` | 1 | guided prompt baseline |
| operations | [anthropics/knowledge-work-plugins/operations/skills/process-doc](https://github.com/anthropics/knowledge-work-plugins/tree/cda82fc853026cda5cfac488ea6d931cf5c89859/operations/skills/process-doc) · `cda82fc853026cda5cfac488ea6d931cf5c89859` | 1 | guided prompt baseline |
| product | [anthropics/knowledge-work-plugins/product-management/skills/write-spec](https://github.com/anthropics/knowledge-work-plugins/tree/cda82fc853026cda5cfac488ea6d931cf5c89859/product-management/skills/write-spec) · `cda82fc853026cda5cfac488ea6d931cf5c89859` | 1 | guided prompt baseline |
| data | [anthropics/knowledge-work-plugins/data/skills/build-dashboard](https://github.com/anthropics/knowledge-work-plugins/tree/cda82fc853026cda5cfac488ea6d931cf5c89859/data/skills/build-dashboard) · `cda82fc853026cda5cfac488ea6d931cf5c89859` | 1 | guided prompt baseline |
| design | [anthropics/knowledge-work-plugins/design/skills/accessibility-review](https://github.com/anthropics/knowledge-work-plugins/tree/cda82fc853026cda5cfac488ea6d931cf5c89859/design/skills/accessibility-review) · `cda82fc853026cda5cfac488ea6d931cf5c89859` | 1 | guided prompt baseline |
| engineering | [anthropics/knowledge-work-plugins/engineering/skills/incident-response](https://github.com/anthropics/knowledge-work-plugins/tree/cda82fc853026cda5cfac488ea6d931cf5c89859/engineering/skills/incident-response) · `cda82fc853026cda5cfac488ea6d931cf5c89859` | 1 | guided prompt baseline |
| small-business | [anthropics/knowledge-work-plugins/small-business/skills/invoice-chase](https://github.com/anthropics/knowledge-work-plugins/tree/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/invoice-chase) · `cda82fc853026cda5cfac488ea6d931cf5c89859` | 6 | guided prompt baseline |
| banking | [anthropics/financial-services/plugins/agent-plugins/model-builder/skills/dcf-model](https://github.com/anthropics/financial-services/tree/18162e3e891fc005e5e44523e392e73a1a202da8/plugins/agent-plugins/model-builder/skills/dcf-model) · `18162e3e891fc005e5e44523e392e73a1a202da8` | 4 | local analysis and prompt baseline |
| law | [anthropics/claude-for-legal/ip-legal/skills/cease-desist](https://github.com/anthropics/claude-for-legal/tree/4a6c651889c97cc9140580363c73e0eb17379c2b/ip-legal/skills/cease-desist) · `4a6c651889c97cc9140580363c73e0eb17379c2b` | 1 | guided prompt baseline |
| office | [anthropics/skills/skills/xlsx](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/xlsx) · `c82f95bc9d46711013adb11f692bcd915f559ce0` | 53 | guided prompt baseline |

## Implementation differences

- Knowledge Work Plugins rely on a host to resolve connector capabilities; eleven selected directories contain a single skill file, while invoice follow-up has five additional references. We require explicit inputs with manual fallback instead of connector discovery or sends.
- DCF includes a validator, troubleshooting and requirements for openpyxl and requests; the parent agent references market-data connectors. Our local model uses only user-supplied assumptions and the Python standard library, and never executes financial actions.
- IP legal source is one skill in scope. Adjacent renewal tooling is not enabled. Missing rights evidence blocks or narrows drafting; nothing is sent.
- XLSX includes scripts, a LibreOffice-based recalculation path, XML validators and standards schemas. This checkpoint supports a workbook review/change plan and creation of a new literal-value workbook; it does not edit existing files or recalculate formulas. Those upstream executables and schemas are not distributed.

## Phase 2 provenance register

[Machine-readable file register](source-inventory.json): 15 pinned capability directories,
75 fetched and purpose-classified files (53 in XLSX), and 13 adjacent connector manifests
listed separately. File bodies were classified, not line-by-line audited. All upstream
source/code/prompts/assets are excluded from redistribution. The register is not a
license grant or security certification.
