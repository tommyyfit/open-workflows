# Licensing decision

The project's original code, instructions and fictional examples are Apache-2.0. Upstream links are provenance for capability research, not a declaration that all files in those repositories can be reused.

- Knowledge Work Plugins: root Apache-2.0 text observed (with unlabeled trailing text in the pinned license); matching module licenses observed for sales, marketing, finance, legal, support, product and data. For the other scopes, no separate module license was located in the inspected tree. Selected, modified methodology excerpts are bundled; upstream executable code and connector configs are not.
- Financial Services and Claude for Legal: Apache-2.0 root licenses observed at the pins. No code, scripts, connectors or notices copied.
- Agent Skills XLSX: applicable `skills/xlsx/LICENSE.txt` and the upstream README identify Apache-2.0 at the pin; this is not blanket clearance of nested third-party schema assets. ISO/IEC/ECMA and Microsoft schema assets and associated scripts are excluded.

Before importing any artifact, review its complete scoped licensing and notices, third-party terms, modification notices and redistribution rights. This is a technical provenance record, not legal advice.

See [source inventory](SOURCE_INVENTORY.md) and [third-party notices](../THIRD_PARTY_NOTICES.md).

## Phase 2 XLSX decision

No borrowed OOXML schemas or Anthropic scripts ship with OpenWorkflows. The
39 XLSX schema entries from ISO, ECMA and Microsoft in the source register
are explicitly excluded; nested redistribution permission is not asserted.
The optional plain-XLSX reader/editor uses a separately installed pinned
openpyxl (MIT) and et-xmlfile (MIT), not bundled code. No upstream
connector credentials, manifests or services are required.

## Native distribution

The active wrappers and edited excerpts identify their upstream repository, exact commit and path. The native ZIP includes the canonical Apache-2.0 text, attribution and the four upstream license texts. The KWP tail is preserved as provenance, not interpreted as new permission. This is a technical review, not a legal opinion.
