# OpenWorkflows — independent connector map

Pinned upstream Anthropic .mcp.json files inspected using exact refs in docs/source-inventory.json on main. The table maps provider names only, not endpoint trust or implementation parity. “Exposed” means a matching read tool is visible to this ChatGPT environment, not that any account is connected, permission granted, or live authentication verified. No credentials were collected, no app was connected, and no external action was executed.

| Upstream configuration | Native tools exposed | No matching native provider tools demonstrated |
|---|---|---|
| `sales/.mcp.json` | Slack, Notion, Google Calendar, Gmail, Google Drive | hubspot, salesforce, close, monday, clay, zoominfo, atlassian, fireflies, apollo, outreach, microsoft-365, similarweb, gong, zoom, otter-ai, calendly, lusha, crunchbase |
| `marketing/.mcp.json` | Slack, Canva, Figma, Notion, Google Calendar, Gmail | hubspot, amplitude, amplitude-eu, ahrefs, similarweb, klaviyo, supermetrics |
| `finance/.mcp.json` | Slack, Google Calendar, Gmail | snowflake, databricks, bigquery |
| `legal/.mcp.json` | Slack, Google Calendar, Gmail | box, egnyte, atlassian, docusign |
| `human-resources/.mcp.json` | Slack, Google Calendar, Gmail, Notion | atlassian |
| `customer-support/.mcp.json` | Slack, Notion, Google Calendar, Gmail | intercom, hubspot, guru, atlassian |
| `operations/.mcp.json` | Slack, Google Calendar, Gmail, Notion | atlassian, asana |
| `product-management/.mcp.json` | Slack, Notion, Figma, Google Calendar, Gmail | linear, asana, monday, clickup, atlassian, amplitude, amplitude-eu, pendo, intercom, fireflies, similarweb |
| `data/.mcp.json` | — | snowflake, databricks, bigquery, hex, amplitude, amplitude-eu, atlassian, definite |
| `design/.mcp.json` | Slack, Figma, Notion, Google Calendar, Gmail | linear, asana, atlassian, intercom |
| `engineering/.mcp.json` | Slack, Notion, GitHub, Google Calendar, Gmail | linear, asana, atlassian, pagerduty, datadog |
| `small-business/.mcp.json` | Canva, Gmail, Google Calendar, Google Drive, Notion, Slack | airwallex, apollo-io, atlassian, clay, docusign, emergent, expensify, gusto, hubspot, intuit-mailchimp, intuit-quickbooks, monday-com, myob, paypal, ramp, ringex-chat, shopify, square, stripe, tiktok, trello, wix, xero, zapier, zoho-books, zoho-crm, zoho-desk, zoho-projects, zoom |
| `plugins/agent-plugins/model-builder/.mcp.json` | — | No readable .mcp.json at this path; not evidence of no dependency |
| `ip-legal/.mcp.json` | Slack, Google Drive | Solve Intelligence, CourtListener, Descrybe |
| skills/xlsx | No connector needed to operate on an authorized local workbook | Google Sheets is a distinct optional native connector, not equivalent to xlsx |

## Implementation constraints

- Use ChatGPT Gmail draft or read capabilities as supported by host; independently approve sending. Calendar, Slack, Notion, Canva, Figma and GitHub edits each retain their own authorization boundaries. No assumption of imported Claude OAuth or provider scopes.
- Google Drive file search and native Google Sheets/Docs are existing surfaces. That does not grant Snowflake/Databricks/BigQuery, CRM, ticketing, billing or research-provider access. For unsupported tools use explicitly supplied authorized artifacts or report blocked; never fake connector data.
- No need to install or call relocated Claude connector URLs. Package build/import and routing behavior remain separately unverified until the native artifact exists.

Pinned financial-services model-builder manifest (`plugins/agent-plugins/model-builder/.claude-plugin/plugin.json`) identifies upstream version **0.1.0**, “DCF, LBO, 3-statement, comps - live in Excel”; it declares no connector. The attempted sibling/parent/root MCP paths did not yield a readable config. Treat any native spreadsheet adaptation as an implementation to prove, not as imported Excel parity.
