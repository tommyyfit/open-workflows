# OpenWorkflows | Project brief for OpenAI

**Status:** open-source candidate under review. This is a draft brief, not an
application, endorsement, claim of community adoption, or request already sent.

## 1. Problem

Small teams, students and first-time operators can get suggestions from generic
chat, but it is hard to tell whether a financial or operational answer was
grounded, whether the right workflow was selected, and whether a tool acted
outside the intended scope. Professional guidance often assumes expensive tools
or access a user does not have.

## 2. What the project ships

OpenWorkflows combines fifteen independently packaged native Skill candidates
with transparent provenance and a review-only workflow. An offline MCP companion
provides deterministic reconciliation, DCF and tabular coverage to supported
local hosts. The user can also run the supplied local commands. Native ChatGPT
or Dot activation has not been demonstrated for this package.

## 3. Why it is useful

- A small business can match statement records and examine ambiguous cases
  without posting accounting entries.
- A student can inspect how discount assumptions change a synthetic valuation,
  with insufficient assumptions marked rather than invented.
- A small team can run a decision workflow using supplied notes while seeing
  what evidence is missing, without auto-sending or changing records.

These are capabilities and proposed uses, not feedback from real customers.

## 4. Architecture, safety and licensing

The archive has no remote transport configuration, and uses an explicit
checksummed resource manifest. Tool calls use local stdio, structured bounded
inputs and review-only outputs. The standard bundle contains no synthetic
financial defaults or upstream executables. Fifteen source methods are traced
to pinned Apache-2.0 Anthropic revisions; excluded schemas and source-specific
notices are documented. No affiliation or endorsement is claimed.

## 5. Evidence and limits

The repository includes tests for reproducible packaging, local tool calls and
unsafe assumptions, plus a controlled fixture and a registered host evaluation
protocol. The offline result is not proof of expected model quality,
time savings or broad adoption. Open issues are live installation,
correct explicit and natural activation, and a real-user pilot.

## 6. Proposed legitimate next step

After independently verifying host usability and obtaining real user evidence,
a core maintainer can ask for feedback or apply through the official
[Codex for Open Source form](https://openai.com/form/codex-for-oss/).
Review the [official program terms](https://learn.chatgpt.com/docs/codex-for-oss-terms)
before applying. Intended Codex use: examine reproducible issues, maintain
fixtures, review contributed patches and check release safety. Program selection
and benefits not guaranteed. No submission is made by this repository.
