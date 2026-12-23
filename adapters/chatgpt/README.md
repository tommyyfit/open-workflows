# Use in ChatGPT or Dots

1. Run `python3 -m openworkflows prompt sales skills/sales/example.json` and paste the output into a fresh conversation, or attach it as plain text. Ask the host to name the workflow and confirm the files it could read.
2. Replace fictional inputs with the minimum redacted evidence necessary. Use an existing connected app only if available, named and approved for a specific read. If unavailable, attach a redacted export. Do not send, publish, schedule, modify external records or start another task.
3. Save the response as plain JSON and run `python3 -m openworkflows validate sales output.json`. Review facts and permissions yourself; structural validity is not truth or approval.

An attachment is not a native Skill installation, a connector or background schedule. This adapter does not install a Skill or plugin. Host features and account eligibility vary. [ChatGPT file uploads](https://help.openai.com/en/articles/8555545-uploading-files-audio-and-videos-to-chatgpt) · [Getting started with a Dot](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot) · [Connected apps](https://help.openai.com/en/articles/11487775-connected-apps-in-chatgpt) · [Native Skills eligibility and controls](https://help.openai.com/en/articles/20001066-skills-in-chatgpt).

## Research Visuals companion

Attach [research-visuals.md](research-visuals.md) for a compact ChatGPT workflow, or attach the complete Skill and its references from the native skill directory. Build the standalone package with `python3 scripts/build_portable_plugin.py --source native --version 0.5.0 --skill research-visuals --out dist/native/Research-Visuals.zip`. The 40 synthetic evaluation cases and blind-review protocol are in [evals/research-visuals](../../evals/research-visuals/README.md). This is an instruction package, not proof of native activation.

## Phase 2 – ChatGPT Dots

1. Download the matching GitHub Actions package, or from the repository root run
   `python3 scripts/build_chatgpt_packages.py dist/chatgpt`.
2. Attach `OpenWorkflows-Dots.md` in your Dot conversation (you can also use one
   workflow Markdown file from the ZIP). In a new conversation, attach again as
   needed. No package installation, API key or connector required.
3. Describe the task, with the necessary redacted input. Example:
   “Use OpenWorkflows to draft a sales call brief from the attached notes. Draft only.”
4. Check evidence, open questions, and approval flags. External actions are out
   of scope; authorized read-only connector access is optional and not bundled.

### Optional native Skills

`python3 scripts/build_agent_skill.py --out dist/skills` produces one archive per
workflow. On an eligible workspace with the Skills UI enabled, import an individual
Skill through that workspace's documented UI; if its uploader requires a directory,
extract that one ZIP. Do not equate packaging validation with live activation.
Official [Skills availability](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)
lists eligible Business, Enterprise, Healthcare and Edu, not standalone Skills upload
on Plus. [Dots](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot)
provides the supported attachment/app-based route. [Plugins](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt)
vary by plan, surface, workspace and region. [Full custom MCP](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt)
is documented for Business and Enterprise/Edu on web and requires authorized setup.
The separate [API Skill service](https://developers.openai.com/api/docs/guides/tools-skills)
would require a Platform account, API authorization and billable use; it is not
used here and we have not installed a Skill on it.
