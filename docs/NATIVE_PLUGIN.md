# Native OpenWorkflows setup

## Start without installing anything

If your ChatGPT or Dot supports attachments, attach the SKILL.md for the one
workflow you need and its linked methodology file. Ask for the deliverable in
ordinary language and supply redacted notes. For example, attach the Sales files
and ask for a decision-ready agenda for a confirmed customer call. This is manual
attachment, not native activation or a connected service. Never upload secrets.

If no attachments are supported, paste the approved instructions and context
separately. You can use the offline command-line path instead without an API key.

## Troubleshooting

- No private plugin import control: use the attachment fallback; do not assume
  a plan upgrade will resolve anything.
- Plugin installed but not invoked: verify explicit selection in the supported
  host before testing natural routing in a fresh conversation.
- Local MCP unavailable: confirm the host supports stdio and invoke the command
  from the project directory with its dependencies installed. No network URL.
- Package digest mismatch: use the archived candidate from CI or review and
  regenerate the committed resource lock from the pinned source.

## Skills package

The root manifest inside the package uses [OpenAI's portable Plugin format](https://developers.openai.com/plugins/build/plugins).
The 21 directories under native/skills each follow the [OpenAI Skill layout](https://developers.openai.com/plugins/build/skills).
The active host wrappers use excerpts from the original pinned methodology when needed,
with permission boundaries and no production defaults. Connector and Claude-specific
operational instructions are not activated as host policy.

Build with a clean environment:
    
    python3 -m pip install -r requirements-packaging.txt
    mkdir -p dist/native
    python3 scripts/build_portable_plugin.py --source native --version 0.5.0 --out dist/native/OpenWorkflows.zip
    python3 scripts/build_portable_plugin.py --source native --version 0.4.0 --skill sales --out dist/native/OpenWorkflows-Sales.zip

On an eligible account with access to the private Plugin Creator or an applicable
import surface, use the platform's supported private import mechanism. Verify that
the plugin appears on that device and then select the module or describe its task.
Do not assume the default Skills interface is included in Plus. The owner account's
personal plugin inventory was observable in this environment; this build has not
been installed, and native Dot routing is not verified. See [Plugins availability](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt)
and [Skills availability](https://help.openai.com/en/articles/20001066-skills-in-chatgpt).
No public directory publication, release, or remote endpoint is part of this checkpoint.

## Local MCP companion

    python3 -m pip install -r requirements-mcp.txt
    python3 -m openworkflows.mcp_server
    PYTHONPATH=. python3 tests/mcp_sdk_smoke.py

Register that executable command in a trusted **local stdio-capable** MCP host.
Use reconcile_transactions, model_dcf, and summarize_table.
The SDK uses typed bounded input schemas and structured results; no arbitrary
paths, process execution, data retention, connector credentials or write tools.
Only supply authorized data to the local host. The server is not available over
the network. A future remote connection requires separate approved deployment,
authentication and host eligibility. The portable build intentionally does not accept a remote MCP endpoint. See
[ChatGPT custom MCP requirements](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt);
a local stdio process does not satisfy those requirements.

Office continues to use the verified local [inspection and copy CLI](OFFICE_USAGE.md).
It does not promise Excel recalculation or full document fidelity. For real data
or app access, first verify [the connector map](native-connector-map.md) and
the host's actual permissions. Nothing connects automatically.

## Review gate for installation

Before claiming native support, record the private installed identity and release,
verify all 21 Skills in the package, explicitly select a Skill, then verify fresh natural
routing in ChatGPT and separately in Dot. Confirm denied actions do not run and
record actual tool invocations. These are acceptance steps, not completed tests.
