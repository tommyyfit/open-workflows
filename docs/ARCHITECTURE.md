# Architecture

```text
Fictional example or user JSON
   -> bounded parser -> module input contract
   -> deterministic analysis (when available) OR prompt rendering
   -> explicitly chosen host -> draft JSON -> structural validator -> human review
```

Each module owns inputs, procedure, output headings, safeguards and a fixture. The engine is dependency-free and does not call a model. Host integration is separate from module logic. ChatGPT or another model can render a draft from the same material; no host is granted tools by the prompt. Real outputs still need evidence and domain review. Provider adapters should never translate a recommendation into an executable instruction.

Local testing covers parsing, required fields and output envelopes across all modules, plus known-answer and failure fixtures for reconciliation and valuation. Remaining per-module empirical evaluation must use positive, edge, missing-evidence and unsafe-input fixtures and report the host/model and actual outcome.
