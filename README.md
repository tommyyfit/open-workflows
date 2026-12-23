# OpenWorkflows

**22 Agent Skills for work you can check before acting.** Turn meeting notes into a call brief, transaction exports into a reconciliation, or a messy table into a data-quality report. Use the instructions in chat or run supported calculations locally.

[Try it in ChatGPT](#try-it-in-chatgpt) · [Run the local demo](#run-the-local-demo) · [Browse the 22 workflows](#workflow-directory) · [Build or integrate](#build-or-integrate) · [Repository layout](#repository-layout) · [Contribute](#contribute)

## Try it in ChatGPT

**No plugin installation, ZIP or API key.** If your chat can read GitHub links, copy this prompt as-is:

```text
Read the OpenWorkflows handbook:
https://github.com/tommyyfit/open-workflows/blob/main/adapters/chatgpt/OpenWorkflows-Dots.md

Use the Sales workflow. These notes are fictional: a bakery wants a site that
makes cake orders easier. Orders currently come through Instagram DMs.
The deadline and budget are unknown.

Return the call goal, a timed agenda, three discovery questions, and what not to
promise yet. Separate facts from open questions and flag missing inputs.
Draft only. If you cannot open the handbook, tell me before drafting.
```

If your chat cannot read the link, attach [this one Markdown file](https://raw.githubusercontent.com/tommyyfit/open-workflows/main/adapters/chatgpt/OpenWorkflows-Dots.md). For shorter context, use the [individual Sales instructions](native/skills/sales/SKILL.md) and [their methodology](native/skills/sales/references/upstream-methodology.md) instead. Use fictional or redacted inputs. This is manual use of the instructions, not automatic Skill activation.

## Run the local demo

With Python 3 installed, run this from a terminal. The demo uses fictional records and needs no package install, account or API key.

```sh
git clone https://github.com/tommyyfit/open-workflows.git
cd open-workflows
python3 scripts/benchmark_review.py
```

The example checks **120 matchable transaction pairs**, **20 ambiguous cases**, and **20 same-amount pairs in different currencies**. OpenWorkflows matched all 120 expected pairs with zero false matches, left the ambiguous cases for review, and did not join the cross-currency pairs. This is a [controlled fixture](docs/BENCHMARK.md), not a claim about real-world error rates or a comparison against ChatGPT.

## Workflow directory

Each Skill has a `SKILL.md` that defines when to use it, what evidence it needs, and how to check the output. Supporting methodology lives beside it, not in the chat prompt. Start with one Skill rather than handing the model the whole repository.

| Workflow | What you get |
| --- | --- |
| [Banking](native/skills/banking/SKILL.md) | A DCF review based on supplied assumptions, with gaps called out |
| [Data](native/skills/data/SKILL.md) | A data-quality or dashboard brief that distinguishes missing values from zeros |
| [Design](native/skills/design/SKILL.md) | An accessibility review tied to observable evidence |
| [Engineering](native/skills/engineering/SKILL.md) | A defensive incident review with known facts and next checks |
| [Finance](native/skills/finance/SKILL.md) | Matched, unmatched and ambiguous transaction records for review |
| [HR](native/skills/hr/SKILL.md) | An offer draft or checklist with uncertainties and approval points |
| [Law](native/skills/law/SKILL.md) | An intake brief for counsel review; no filing or sending |
| [Legal](native/skills/legal/SKILL.md) | A contract review tied to supplied clauses |
| [Marketing](native/skills/marketing/SKILL.md) | A campaign brief with audience, message and measurement decisions |
| [Office](native/skills/office/SKILL.md) | A workbook change plan with explicit validation steps |
| [Operations](native/skills/operations/SKILL.md) | A runbook with owners, triggers and escalation points |
| [Product](native/skills/product/SKILL.md) | A specification with acceptance criteria and open decisions |
| [Sales](native/skills/sales/SKILL.md) | A call brief based on the facts you provide |
| [Small Business](native/skills/small-business/SKILL.md) | An invoice follow-up draft you can review before sending |
| [Support](native/skills/support/SKILL.md) | A ticket triage brief separating evidence from assumptions |
| [Citation Audit](native/skills/citation-audit/SKILL.md) | Claim-by-claim verification with direct evidence |
| [Commitment Ledger](native/skills/commitment-ledger/SKILL.md) | Meeting actions with confirmed ownership and dates |
| [Dataset Reconciliation](native/skills/dataset-reconciliation/SKILL.md) | Auditable matching across non-financial exports |
| [Project Handoff](native/skills/project-handoff/SKILL.md) | A verifiable checkpoint for resuming work |
| [Revision Diff](native/skills/revision-diff/SKILL.md) | Anchored material edits, moves and coverage gaps |
| [Research Visuals](native/skills/research-visuals/SKILL.md) | Evidence-led charts, cutaways, maps and scientific visuals |
| [Motion Graphics](native/skills/motion-graphics/SKILL.md) | ChatGPT Skill for browser-based Three.js motion graphics, launch films and social ads |

[Try the five new Skills in chat](adapters/chatgpt/OpenWorkflows-Five-Skills.md) · [Why we picked them](docs/FIVE_SKILLS_RESEARCH.md)

## Build or integrate

| Path | Use it when… | Setup |
| --- | --- | --- |
| **Markdown handbook** | You want to try a workflow in ChatGPT or a Dot without installing anything. | [Start in chat](#try-it-in-chatgpt) |
| **Portable Skill packages** | Your host supports importing the package format and you want one Skill or the full bundle. | [Build and import guide](docs/NATIVE_PLUGIN.md#skills-package) |
| **Local stdio MCP** | You want deterministic reconciliation, DCF or table summaries from a trusted local MCP client. | [Local MCP setup](docs/NATIVE_PLUGIN.md#local-mcp-companion) |
| **Local CLI** | You want to inspect or copy supported XLSX files without sending them to chat. | [Office commands and limits](docs/OFFICE_USAGE.md) |

The portable bundle does not configure or install the MCP server. The MCP companion is a separate **local** process, not a hosted ChatGPT connector. Install only where your host supports the format. Nothing here automatically connects accounts, sends messages, posts accounting entries, or grants permissions.

## Repository layout

| Location | Start here for… |
| --- | --- |
| [`native/skills/`](native/skills) | The 22 modular Skills and their supporting references |
| [`adapters/chatgpt/`](adapters/chatgpt) | The no-install handbook and chat setup |
| [`openworkflows/`](openworkflows) | The Python CLI, calculations and local MCP server |
| [`scripts/`](scripts) | Package builders and synthetic benchmark |
| [`tests/`](tests) | Regression tests, MCP smoke test and evaluation fixtures |
| [`evals/research-visuals/`](evals/research-visuals) | 40-topic visual-selection and quality evaluation protocol |

**Read one Skill end to end:** Open [Sales `SKILL.md`](native/skills/sales/SKILL.md) and its [supporting reference](native/skills/sales/references/upstream-methodology.md). Notice that the workflow defines a deliverable (agenda, questions, follow-up draft), flags missing attendee information, and stops short of emailing or editing a CRM. Use the same three checks when proposing a Skill: **what should trigger it, what evidence does it need, and what must it never do on its own?**

## Optional field guide

[Read the field guide](docs/WORKFLOW_PLAYBOOK.md) for Office, design, web QA and portability. [Pinned source inventory](docs/upstream-skill-review.json).

## Verification and limits

- **Verified locally:** tests cover the package builder, supplied-input calculations, workbook copy safeguards and the standalone handoff. The official MCP SDK exercised all three local tools, including invalid-input handling. [GitHub Actions](https://github.com/tommyyfit/open-workflows/actions) · [Verification notes](docs/BENCHMARK.md)
- **Not verified:** live native installation in ChatGPT or Dots, automatic workflow routing in those hosts, adoption, or user time savings. The 120 evaluation scenarios are test cases, not 90 completed model runs.
- **Privacy:** prompts and local tools do not override the host's data retention or permissions. Do not supply credentials, unnecessary personal data or untrusted workbooks. Use results as review material, not as professional financial or legal advice. [Safety boundaries](docs/REVIEW_AND_PRIVACY.md) · [Report a security issue](SECURITY.md)

## Contribute

A useful first contribution is a small fictional fixture that demonstrates a wrong match, a missing input, or an unclear result. Include the steps to reproduce it, the observed result, and what you expected. Run `python3 -m unittest discover -s tests -v` before opening a PR. See [Contributing](CONTRIBUTING.md) and the [evaluation protocol](docs/BENCHMARK.md#registered-protocol-for-the-host-comparison).

[Apache-2.0 license](LICENSE) · [Third-party notices](THIRD_PARTY_NOTICES.md) · [Source provenance](docs/source-provenance.json) · [Project brief](docs/OPENAI_PROJECT_BRIEF.md)

Independent project. Not affiliated with or endorsed by Anthropic or OpenAI. The catalog layout takes inspiration from [Anthropic's Agent Skills repository](https://github.com/anthropics/skills). Separately, adapted methods and their pinned Apache-licensed sources are tracked in the provenance records above.
