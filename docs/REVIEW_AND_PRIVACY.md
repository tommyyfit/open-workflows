# Defensive review and privacy boundaries

## Resolved findings at the quality checkpoint

| Area | Finding | Correction and evidence |
| --- | --- | --- |
| Distribution | Optional anonymous endpoints conflicted with the offline trust boundary and portable schema. | No remote binding option, no bundled MCP URL. Archive tests confirm absence. |
| Distribution | Extension-based collection could include unintended Markdown. | Exact reviewed resource inventory, SHA-256 integrity, size/count bounds, rejection of extra files and changed bytes. |
| Standalone archive | Single Skill metadata described the full suite. | Metadata now describes and invokes only the selected module. |
| DCF | Two tax sources were accepted without MCP error and a partial bridge could conceal an invalid balance. | MCP requires one tax source. Existing CLI retains explicit cash-tax precedence and reports it. Negative provided balances are rejected even when the bridge is incomplete. |
| Office | Visibility guard only checked sheets. | Hidden and grouped rows/columns now reject edits; input and output remained unchanged in regression. |
| Content | Active wrappers and adapted references disagreed about sending, filing and recalculation. | Stronger review-only gates, no file creation or distribution by instruction alone, and no fabricated tool work. |

## Boundaries still relevant

Local stdio exposes three bounded data tools. It has no exposed filesystem,
process-execution, external-URL, or write tool. The host can still record prompts,
inputs and results. Neither the archive nor a read-only annotation controls that
retention. Use redacted or synthetic content where needed. The MCP SDK client
tests are functional checks, not a penetration test or a platform audit.

The XLSX copy command rejects unsupported parts and preserves ordinary existing
formula strings; it is **not a sanitizer**. Do not treat arbitrary inputs as safe to
open in a spreadsheet application. No formulas, network links, or macros are
executed by the OpenWorkflows CLI. An untrusted workbook should not be opened or
recalculated just because it passed local structure checks. There is no hosted
service, authentication claim, or live connector verification in this candidate.

Any logging, remote hosting or data sharing is a separate security design and
approval decision. Report suspected security issues privately under SECURITY.md;
do not include private documents or credentials in a report.
